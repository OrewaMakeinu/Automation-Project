import socket#importing socket from python
from config import HOST, PORT, RECEIVE_FOLDER
from transfer import receive_file# importing host, port, and receive folder variables from config file

server = socket.socket(socket.AF_INET,socket.SOCK_STREAM) 

server.bind((HOST,PORT))#binding the server socket with server's ip and port no.

server.listen()#here server waiting for client request

print(f"server listening on{HOST}:{PORT}")#server listening on{HOST}:{PORT} this will be print till client request

conn, addr = server.accept()#when request arrives it will accept the request and give conn and addr a specific one on one room with server for the respective client 

print(f"Connected by {addr}")#it will print the addr of the connected client 
command = conn.recv(1024).decode()
if command == "photo":
    receive_file(conn, RECEIVE_FOLDER)

conn.close()
server.close()

