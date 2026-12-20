
import socket
import os

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client_socket.connect(("127.0.0.1", 5001))

print("Connected to server successfully!")

filename = input("Enter file name: ")

if not os.path.exists(filename):
    print("File not found!")
else:
    with open(filename, "rb") as file:
        while True:
            data = file.read(1024)
            if not data:
                break
            client_socket.sendall(data)

    client_socket.shutdown(socket.SHUT_WR)
    print("File sent successfully!")

client_socket.close()
