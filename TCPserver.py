from socket import *
import os

serverPort = 12000
serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind(('', serverPort))
serverSocket.listen(5)

UPLOAD_DIR = "/cloud/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

print("The server is ready to receive")

while True:
    connectionSocket, addr = serverSocket.accept()
    print("Connected from", addr)

    command = connectionSocket.recv(1024).decode()

    if command.startswith("UPLOAD"):
        parts = command.split()
        filename = parts[1]
        filesize = int(parts[2])

        filepath = os.path.join(UPLOAD_DIR, filename)

        with open(filepath, "wb") as f:
            remaining = filesize
            while remaining > 0:
                data = connectionSocket.recv(1024)
                f.write(data)
                remaining -= len(data)

        print(f"File {filename} uploaded successfully")
        connectionSocket.send(b"UPLOAD SUCCESS")

    connectionSocket.close()
