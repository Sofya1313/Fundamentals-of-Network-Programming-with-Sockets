import socket

print("UDP server is listening on 9091") 
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(('', 9091))

while True:
    data, addr = sock.recvfrom(1024)
    print("UDP received from", addr, ":", data.decode()) 
    sock.sendto(data, addr)  

