#xcaptain_config_module

import sys
from pathlib import Path

PROJECT_ROOT = Path(r"D:\ENGINEERING\X-PLANE\XCAPTAIN\PYTHON\X_CAPTAIN")

if str(PROJECT_ROOT) not in sys.path:
	sys.path.insert(0, str(PROJECT_ROOT))	

ROOT=Path(__file__).parent.parent #(This is SO WRONG. Where do I file my RFC?)

import UTILITIES.xcaptain_filemanager as file_manager

DATAREFS_CONFIGURATION=ROOT/"CONFIGURATION FILES"/"xcaptain_datarefs.json"
NETWORK_CONFIGURATION=ROOT/"CONFIGURATION FILES"/"xcaptain_configuration.json"

def get_configuration(configuration_file):
	return file_manager.load_file(configuration_file)

def get_server_ip(configuration):
	try:		
		server_ip = configuration.get("server_ip")
		if not server_ip:
			raise ValueError('JSON missing "server_ip"')
		return server_ip
	except Exception as e:
		print("IP error:",e)
		return None

def get_server_port(configuration): 
	try:
		server_port = int(configuration.get("rx_port"))
		if not server_port:
			raise ValueError('JSON missing "rx_port"')
		return server_port
	except Exception as e:
		print("Port() error:",e)
		return None


def configure_server():
	configuration=get_configuration(NETWORK_CONFIGURATION)
	server_ip=get_server_ip(configuration)
	server_port=get_server_port(configuration)
	return server_ip,server_port
