#config.py

HOST = "0.0.0.0"#this server will listen to all network interfaces
PORT = 5000#the tcp portused for file transfer
BUFFER_SIZE = 4096#files transfer size 4kb or 4096bytes at a time.

SEND_FOLDER = "send_files"#file sending  
RECEIVE_FOLDER = "received_files"#file recieving 

ENCODING = "utf-8"#use for sending text messages

DISCOVERY_PORT = 5001#automatic device discovery

