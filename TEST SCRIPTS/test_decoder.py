#test decoder

import sys
from pathlib import Path
import struct
import json
import zlib
import logging
from rich.console import Console

logging.basicConfig(
	filename="xcaptain.log",
	level=logging.DEBUG,
	format="%(asctime)s %(levelname)s %(filename)s:%(lineno)d %(funcName)s %(message)s"
	)

###!!!===========================================
### REPLACE "insert working directory here" with the directory that will contain your test_scripts and network directories:
### working_directory --|
###					  --|test_scripts
###					  --|network
###!!!============================================

PROJECT_ROOT = Path(r"D:\ENGINEERING\x-plane\xCaptain\PYTHON\X_CAPTAIN")

if str(PROJECT_ROOT) not in sys.path:
	sys.path.insert(0, str(PROJECT_ROOT))	
	
from NETWORK.xcaptain_presentation_encoder import encoder
from NETWORK.xcaptain_presentation_decoder import handler
from NETWORK.xcaptain_presentation_decoder import presentation_decoder
import UTILITIES.xcaptain_filemanager as file_manager
import UTILITIES.xcaptain_md as md
from NETWORK.xcaptain_gateway_dispatch import gateway_dispatch as dispatch
from NETWORK.xcaptain_gateway_events import event_codes,event_printer
from NETWORK.xcaptain_config_module import DATAREFS_CONFIGURATION

console=Console()

#============================

def main():

	_dispatch=dispatch()
	_event_codes=event_codes()

	_encoder=encoder(md)
	_decoder=presentation_decoder(md)
	_handler=handler(_decoder,_dispatch,_event_codes)

	_printer=event_printer(_dispatch,_event_codes)

	peer_data=bytearray()	
	_package=True
		
	
	_dispatch.subscribe(_event_codes.NEW_PEER_MESSAGE,h_NEW_PEER_MESSAGE)	
	
	
	###=============================
	#  ENCODE TEST MESSAGE
	###=============================
	# Get a JSON to encode
	
	
	while True:
		input_value = input("enter a valid JSON string: \n" )
		logging.debug(f"[input_value] {input_value}")
		if input_value=="done":
			break			 
				
		if input_value=="file":			  
			
			test_dictionary=file_manager.load_file(DATAREFS_CONFIGURATION)
		else:
			#Turn it into a dictionary
			test_dictionary=json.loads(input_value)
			
		console.log("test_decoder:test_dictionary",test_dictionary)

		#get the encoded package
		encoded_package=_encoder.encode_message(test_dictionary)
		logging.debug(f"[encoded_package]: {encoded_package}")
		console.log("test_decoder:encoded_package", encoded_package)
		
		peer_data.extend(encoded_package)
		logging.debug(f"[peer_data] {peer_data} {len(peer_data)}")
		
	#for partial package testing.
	package_part_one=peer_data[:4]
	package_part_two=peer_data[4:13]
	package_part_three=peer_data[13:27]
	package_part_four=peer_data[27:len(peer_data)-4]
	
	###=====================================
	### EVENT TEST
	###=====================================
	
	
	print ("\n [subscriber list] \n")
	logging.debug(_dispatch.list_subscribers())	
	
	print("\n[main test]\n")	
	_dispatch.on_event(_event_codes.READ_DATA,peer_data)
	print ("\n")
	#=======================
	### FRAGMENTED STREAM TEST
	#======================
	
	print ("[fragment_test]\n")	
	
	_dispatch.on_event(_event_codes.READ_DATA,package_part_one)
	#console.log(log_locals=True)
	_dispatch.on_event(_event_codes.READ_DATA,package_part_two)
	#console.log(log_locals=True)
	_dispatch.on_event(_event_codes.READ_DATA,package_part_three)
	#console.log(log_locals=True)
	_dispatch.on_event(_event_codes.READ_DATA,package_part_four)
	#console.log(log_locals=True)
	
def h_NEW_PEER_MESSAGE(package):
	#print (f"[TEST_DECODER] : [NEW_PEER_MESSAGE]: {package}")
	console.log("test_decoder:new_peer_message", package)

if __name__=="__main__": main()
	