#Build manifest

import shutil
import os

current_path=os.getcwd()
parent_path=os.path.dirname(current_path)
source_path=os.path.join(parent_path,"X_CAPTAIN")



f=open("manifest.txt",encoding="utf-8")
#print (f.read())

for line in f:
	filename=line.strip()	
	source_filename=os.path.join(source_path,filename)	
	print (source_filename)
	
	destination_filename=os.path.join(current_path,filename)
	print(destination_filename)
	
	shutil.copy(source_filename,destination_filename)
	
	
