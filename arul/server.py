import socket

s=socket.socket()
s.bind(('localhost', 1234))
s.listen(1)
conn, _ =s.accept(); print(conn.recv(1024).decode())