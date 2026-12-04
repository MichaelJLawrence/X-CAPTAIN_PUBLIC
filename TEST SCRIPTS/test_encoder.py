#test encoder

import sys
from pathlib import Path
import struct
import json
import zlib
import logging


PROJECT_ROOT = Path(r"D:\ENGINEERING\X-PLANE\XCAPTAIN\PYTHON\X_CAPTAIN")

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))   
    
	
import NETWORK.xcaptain_presentation_encoder as presentation_encoder
import NETWORK.xcaptain_gateway_dispatch as gateway_dispatch
import UTILITIES.xcaptain_md as md

logging.basicConfig(
	filename="xcaptain.log",
	level=logging.DEBUG,
	format="%(asctime)s %(levelname)s %(filename)s:%(lineno)d %(funcName)s %(message)s"
	)


#============================
class event_codes:
	NEW_APPLICATION_DATA=0X09
	NEW_PEER_MESSAGE=0X10
	


#Handle NEW_PEER_MESSAGE event
def h_NEW_PEER_MESSAGE(package):
	print(f"[package received]: {package}")


def main():

	#pretend to be factory and do injection
	encoder=presentation_encoder.encoder(md)
	dispatch=gateway_dispatch.gateway_dispatch()
	codes=event_codes()
	handler=presentation_encoder.handler(encoder,dispatch,codes)
	read_buffer=bytearray()
	
	#Subscribe to the NEW_PEER_MESSAGE event with h_NEW_PEER_MESSAGE
	dispatch.subscribe(codes.NEW_PEER_MESSAGE,h_NEW_PEER_MESSAGE)
			
	# Get a JSON to encode
	input_value = input("enter a valid JSON in the form {\"key\":\"value\"}\n" )
	
	#Turn it into a dictionary
	try:
		application_data=json.loads(input_value)
	except:
		print (f"This does not look like a json string.")
		
	#fire event
	dispatch.on_event(codes.NEW_APPLICATION_DATA,application_data)

if __name__=="__main__": main()