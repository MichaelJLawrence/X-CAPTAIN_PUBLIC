#NETWORK.xcaptain_gateway_events

from rich.console import Console

class event_codes:
	SOCKET_CONNECTED=0X005
	HOST_CONNECTED=0X01
	HOST_DISCONNECTED=0X015
	READ_DATA=0X02
	READ_DATA_ERROR=0X025
	CONNECTION_ERROR=0X03
	READ_MESSAGE=0X04
	RESET_CONNECTION=0X05
	DELIVER_PACKAGE=0X06
	SEND_PEER_MESSAGE=0X07
	ENCODER_ERROR=0X08
	NEW_PEER_MESSAGE=0X09
	DATA_INTEGRITY_ERROR=0X10
	
class event_printer:
	console=Console()
	
	def __init__(self,dispatch,event_codes):
		self.dispatch=dispatch
		self.event_codes=event_codes
		self.dispatch.subscribe(self.event_codes.HOST_CONNECTED,self.h_HOST_CONNECTED,100)
		self.dispatch.subscribe(self.event_codes.READ_DATA,self.h_READ_DATA,100)
		self.dispatch.subscribe(self.event_codes.CONNECTION_ERROR,self.h_CONNECTION_ERROR,100)		
		self.dispatch.subscribe(self.event_codes.NEW_PEER_MESSAGE,self.h_NEW_PEER_MESSAGE)
	
	def h_HOST_CONNECTED(self,conn,addr):		
		print ()
		print (f"[EVENT_PRINTER]: [HOST_CONNECTED] {conn}, {addr}")		
	
	def h_READ_DATA(self,read_data="NO_DATA"):
		print()
		#print (f"[EVENT_PRINTER] [READ_DATA] : {read_data}")		
		self.console.log("event_printer:read data:", read_data)
		
	
	def h_CONNECTION_ERROR(self,conn):
		print()
		print ("[EVENT_PRINTER].[CONNECTION_ERROR] {conn}, {addr}")		

	def h_NEW_PEER_MESSAGE(self,peer_message="NO DATA"):		
		print()
		#print (f"[EVENT_PRINTER] : [NEW_PEER_MESSAGE] {peer_message}")
		self.console.log("event_printer:new_peer_message",peer_message)

	def h_DATA_INTEGRITY_ERROR(self):
		print()
		print(f"[EVENT PRINTER]: [DATA_INTEGRITY_ERROR]")
		
	