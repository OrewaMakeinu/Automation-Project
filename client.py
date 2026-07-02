import socket #importing socket
from config import PORT,SEND_FOLDER#importing port from config file
from transfer import send_file
from gesture import capture_photo
import os
SERVER_IP = input("Enter Server IP: ")#asking for server's ip from user 

client = socket.socket(socket.AF_INET,socket.SOCK_STREAM)#creating a client end tcp socket to communicate using IPv4

client.connect((SERVER_IP,PORT))#it sends a connection request to the server socket

print("Connected to server")#print connection successful

file_path = capture_photo()
if file_path:
    send_file(client,file_path)
client.close()
