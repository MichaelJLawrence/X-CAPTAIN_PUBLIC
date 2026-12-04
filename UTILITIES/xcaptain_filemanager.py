	#UTILITIES.xcaptain_filemanager.py
import os
import json
from rich.console import Console

console=Console()

###==============================
### DEPRACATED 261201 by network.xcaptain_config_module
###==============================


def load_file(full_path):
	#We will now get the full path and name from the caller, who will be using xcaptain_config_module to 
	#read the full file path.
	
	try:
		
		with open(full_path, "r") as f:
			data = json.load(f)
		return data
	
	except Exception as e:
		print(f"[X-CAPTAIN] filemanager failed to load {full_path}: {e}")
		return None

def save_datarefs(DATAREFS,full_path):	 
	
	try:		
		with open(full_path,"w") as f:
			json.dump(DATAREFS,f,indent=2)
	except Exception as e:
		print(f"[X-CAPTAIN] filemanager failed to save {full_path}: {e}")
		

	