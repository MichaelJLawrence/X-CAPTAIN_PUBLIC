#x-captain_tcp_module
"""
Provides TCP socket management
"""
import sys
import socket
import os
import json
import logging

def tcp_listen(server_ip,server_port):
	#open a socket
	server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
	server.bind((server_ip,server_port))
	server.listen(1)
	return server
	
def tcp_accept(server):
	#accept tcp connection and return the socket
	conn,addr=server.accept()  
	print (f"[tcp_accept]:[conn] {conn} [addr] {addr}")
	return conn,addr #where addr=IP/TCP of client and conn = the connection opened up when 
	#server accepts the connection

def tcp_connect(server_ip,server_port):
	conn=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
	conn.connect((server_ip,server_port)) #used by client.	  
	return conn
		
def tcp_close(sock):
	sock.close()
	
	