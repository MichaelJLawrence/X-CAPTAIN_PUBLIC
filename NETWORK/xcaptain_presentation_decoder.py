#xcaptain_presentation_decoder
###=================================
### TESTED 261128
###=================================

###================================
### !!!BACKLOG 004!!!
### This is a state machine, which must follow the rule:
### Always be in one and only one state
###================================



import struct
import json
import zlib
import logging
from rich.console import Console

console=Console()

class handler:
	def __init__(
	self,
	decoder,
	dispatch,
	event_codes
	):
		self.decoder=decoder
		self.dispatch=dispatch
		self.event_codes=event_codes
		dispatch.subscribe(self.event_codes.READ_DATA,self.h_READ_EVENT)
	
	def h_READ_EVENT(self,peer_data):

		self.decoder.put_data(peer_data)

		while True:
			
			#Check to see if decoder can give us a package

			package=self.decoder.read_data()			

			#If we don't get a package back, exit.
			if not package:
				break

			logging.info(f"[package]: {package}")
			self.dispatch.on_event(self.event_codes.NEW_PEER_MESSAGE,package)
		
class presentation_decoder:
	def __init__(self,md):
		self.read_buffer=bytearray()		
		self.header=0
		self.payload_len_hash=0
		self.payload_hash=0		
		self.payload_len=0
		self.payload=None
		self.md=md

###===================================
### NOTE: payload variables are stored at class level because they need to persist through multiple calls
### when read_buffer doesn't have a complete package after getting partial data in READ_DATA event.
###===================================
		
	HEADER_FORMAT = ">II"	# 2X4 byte unsigned int.  4 bytest for crc_header  4 bytes for len_header.	
	HEADER_SIZE = struct.calcsize(HEADER_FORMAT)  # Exactly 4 bytes total
	FIELD_FORMAT=">I"
	FIELD_SIZE=struct.calcsize(FIELD_FORMAT)

	#Write peer_data to read_buffer		
	def put_data(self,peer_data):
		try:
			self.read_buffer.extend(peer_data)			
		except Exception as buffer_error:
			logging.exception(f" [buffer_error]: {buffer_error}")

	def read_data(self):		
		try:
			#If buffer is empty, exit
			if not self.read_buffer:
				return None
			
			#If we don't have header yet, exit
			if not self.get_header():			  
				return None
			
			#If we don't have payload_len yet, exit
			if not self.get_payload_len():
				return None
			
			#Otherwise, return whatever the package reader gives us.		
			return self.get_payload()
			
		except Exception as read_data_error:
			logging.exception(read_data_error)
		
	def get_header(self):				  
		
		try:		
			#We already have header
			if self.header:		  
				return True		  

			#If we don't have enough in the buffer to extract headers, exit.
			if len(self.read_buffer)<self.HEADER_SIZE:
				return None

			#read headers from buffer.  We just need to read them, we don't need to unpack them.			
			#Data integrity check will pack and hash, so we compare bytes.			
			
			#payload_len_hash
			self.payload_len_hash=self.read_buffer[:self.FIELD_SIZE]		  
			del self.read_buffer[:self.FIELD_SIZE]
			
			#payload_hash
			self.payload_hash=self.read_buffer[:self.FIELD_SIZE]
			del self.read_buffer[:self.FIELD_SIZE]					
			
			#log and return
			logging.debug(f"[payload_len_hash:] {self.payload_len_hash} [payload_hash]: {self.payload_hash}")
			
			#Set the state variable and return the header tuple
			self.header=True
			return self.payload_len_hash,self.payload_hash
			
		except Exception as get_header_error:
			logging.exception(f"[get_header_error]: {get_header_error},")

	
	def get_payload_len(self):
		
		#If we already have a payload_len, we exit
		if self.payload_len:
			return True

		try:
			#See if we have enough bytes in buffer to make up a payload_len field
			if len(self.read_buffer)<self.FIELD_SIZE:
				return None
				
			#Get payload_len field
			payload_len=self.read_buffer[:self.FIELD_SIZE]
				
			#Decode it
			payload_len=self.md.decode_field(payload_len)				
			logging.debug(f"[payload_len]: {payload_len}")
				
			#Verify hash of received payload_len field against received hash.			
			if not self.md.verify_field(payload_len,self.payload_len_hash):
				#Fire an event.  This will be used by something else to reset the connection
				dispatch.on_event(DATA_INTEGRITY_ERROR)
				raise ValueError("PAYLOAD_LEN_INTEGRITY_FAIL")
				
			
			#write the state variables
			self.payload_len=payload_len
						
			#Consume bytes read
			del self.read_buffer[:self.FIELD_SIZE]
			logging.debug(f"[payload_len]: {payload_len}")
			
			return payload_len

		except ValueError as hash_error:
			logging.exception(hash_error)
		
		except Exception as get_payload_len_error:
			logging.exception(f"[get_payload_len_error]: {get_payload_len_error}")
	
	def get_payload(self):
		
		try:

			#See if we have payload_len						
			if not self.payload_len:
				return None
	 
			#Check to see if the full package is in the buffer
			if len(self.read_buffer)<self.payload_len:											
				return None

			#Extract payload from buffer		
			payload=self.read_buffer[:self.payload_len]

			#Decode payload		
			payload=self.md.decode_payload(payload)
			
			#Check hash of received payload against received payload hash.
			if not self.md.verify_payload(payload,self.payload_hash):
				dispatch.on_event(DATA_INTEGRITY_ERROR)
				raise ValueError("PAYLOAD_INTEGRITY_FAIL")
			#payload_check=self.md.hash_payload(payload)
			#if payload_check!=self.payload_hash:
				return None

			#Consume the package so next header is next in line.
			del self.read_buffer[:self.payload_len]
			
			#Reset header
			self.payload_len_hash=0
			self.payload_hash=0
			self.header=0
			self.payload_len=0
			self.payload=None
			
			logging.debug(f"[_payload]: {payload}")			
			
			return payload
		
		except Exception as get_payload_error:
			logging.exception(f"[get_payload_error]: {get_payload_error}")
		

