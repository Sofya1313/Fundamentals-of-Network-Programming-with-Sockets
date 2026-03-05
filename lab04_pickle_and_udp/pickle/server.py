import socket
import pickle

print("pickle server is listening on 9090") 
sock = socket.socket()
sock.bind(('', 9090))
sock.listen(1)

conn, addr = sock.accept()
print("new pickle client", addr)

data = conn.recv(4096)
obj = pickle.loads(data)        
print("received pickled object:", obj)
conn.send(pickle.dumps(obj))     
conn.close()
sock.close()
