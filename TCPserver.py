from socket import *
import os

serverName = "192.168.56.101"
serverPort = 12000

clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName, serverPort))

filepath = input("Enter file path: ")

filename = os.path.basename(filepath)
filesize = os.path.getsize(filepath)

command = f"UPLOAD {filename} {filesize}"
clientSocket.send(command.encode())

with open(filepath, "rb") as f:
    while True:
        data = f.read(1024)
        if not data:
            break
        clientSocket.send(data)

response = clientSocket.recv(1024)
print("Server:", response.decode())

clientSocket.close()
