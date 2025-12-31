import socket

PORT = 3320
DEST_IP = "127.0.0.1"

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
dest_addr = (DEST_IP, PORT)
sock.connect(dest_addr)

while True:
    message = input("> ")
    sock.send(message.encode() + b'\n')
    
    if message == "exit":
        break

sock.close()