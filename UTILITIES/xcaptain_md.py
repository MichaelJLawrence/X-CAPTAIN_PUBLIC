#xcaptain_md

import zlib
import struct
import json
import logging

###====================================================================
### To process a payload:(Use the ORIGINAL, not it's encoded form.)
### 1.  Use encode_dictionaary to get the byte-stream.  
### 2.  Use md_payload to get the byte-stream and crc it.
###-------------------------------------------------------------------
### To process an field field:(Use the ORIGINAL, not its encoded form.)
### field fields MUST be an integer no greater than 4 bytes (32 bit)
### 1.  Use encode_field to generate a fixed-length 4-byte stream of the field
### 2.  Used md_field to generate an encoded crc of the encoded field.
###==================================================================

HEADER_FORMAT = ">II"	# 2X4 byte unsigned int.  4 bytest for crc_field  4 bytes for len_field.	
HEADER_SIZE = struct.calcsize(HEADER_FORMAT)  # Exactly 4 bytes total
FIELD_FORMAT=">I"
FORMAT_SIZE=struct.calcsize(FIELD_FORMAT)
PAYLOAD_DATA = "payload"
FIELD_DATA="field"


def encode_field(data):
	##Will only work with 4-byte fixed-length field
	try:
		_encode_field=struct.pack(FIELD_FORMAT,data)
		return _encode_field
	except Exception as encode_field_error:
		logging.exception(f"[encode_field_error]: {encode_field_error}")

#encodes any payload into a serialized byte stream. 
#Creates a variable length byte stream.
def encode_payload(data):
	try:
		_encode_payload=json.dumps(data).encode("utf-8")
		return _encode_payload
	except Exception as encode_payload_error:
		logging.exception(f"[json_error]: {encode_payload_error}")

#Encodes payload, creates crc of the encoding and then encodes that for streaming.
#The is the two-step process that makes handling in the decoder simpler.
def hash_payload(data):	
	try:
		_hash_payload=encode_field(zlib.crc32(encode_payload(data)))
		return _hash_payload
	except Exception as hash_payload_error:
		logging.exception(f"[hash_payload_error]: {hash_payload_error}")
	
#Packs a field field, creates the crc of the pack and then packs that for streaming.
#The is the two-step process that makes handling in the decoder simpler.
def hash_field(data):
	try:
		_hash_field=encode_field(zlib.crc32(encode_field(data)))
		return _hash_field
	except Exception as hash_field_error:
		logging.exception(f"[hash_field_error]: {hash_field_error}")
	
#Decode a 8-byte field (2x4).  
def decode_header(data):
	try:
		_field_one,_field_two=struct.unpack(HEADER_FORMAT,data)
		return _field_one,_field_two
	except Exception as decode_field_error:
		logging.exception(f"[decode_field_error]: {decode_field_error}")

def decode_field(data):
	try:
		_field=struct.unpack(FIELD_FORMAT,data)[0]
		return _field
	except Exception as decode_field_error:
		logging.exception(f"[decode_field_error]: {decode_field_error}")

#Decode an encoded json string and deserialize into dictionary
def decode_payload(data):	
	try:
		_decode_payload=data.decode("utf-8")
		payload=json.loads(_decode_payload)
		return payload
	except Exception as decode_payload_error:
		logging.exception(f"[decode_payload_error]: {decode_payload_error}")

def verify_payload(payload,payload_hash):
	check_payload=hash_payload(payload)
	return payload_hash==check_payload
	
def verify_field(field_data,field_hash):
	check_field=hash_field(field_data)
	return check_field==field_hash
	

	
