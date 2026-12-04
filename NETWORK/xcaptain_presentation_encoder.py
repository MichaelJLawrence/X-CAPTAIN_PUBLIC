#presentation_encoder
import struct
import json
import zlib
import logging


class handler:
	def __init__(self,encoder,dispatch,event_codes):		
		self.encoder=encoder
		self.dispatch=dispatch
		self.event_codes=event_codes		
		dispatch.subscribe(event_codes.NEW_APPLICATION_DATA,self.h_NEW_APPLICATION_DATA)
	
	def h_NEW_APPLICATION_DATA(self,application_data):
		#Handler for NEW_APPLICATION_DATA event
		package=self.encoder.encode_message(application_data)
		if package:
			self.dispatch.on_event(self.event_codes.NEW_PEER_MESSAGE, package)
		else:			
			self.dispatch.on_event(self.event_codes.ENCODER_ERROR)

class encoder:
	def __init__(self,md):
		self.md=md
		
###***** TEST COMPLETED 261118 *****###

###===============================================================
### Header is made up of hashed fields for payload_len and payload
### Let's not have a semantical debate about hashing. We're generating unique correspondant data with a one-way function. Close enough
###===============================================================
	
	def encode_message(self,application_data):

		#Serialize, encode and hash payload.(MUST be a dictionary)
		try:		
			payload = self.md.encode_payload(application_data)
			payload_hash=self.md.hash_payload(application_data)
		
			#Calculate, encode and hash the payload length header
			payload_len=self.md.encode_field(len(payload))
			payload_len_hash=self.md.hash_field(len(payload))
			logging.debug(f"[encoder payload_len]: {len(payload)} [encoder payload_len_hash]: {payload_len_hash}")
		
			#Assemble package
			header=payload_len_hash+payload_hash
			package=header+payload_len+payload		
			logging.debug(f"[package]: {package}")
			return package 
		
		except Exception as encode_error:
			logging.exception(f"[encode_error]: {encode_error}")
