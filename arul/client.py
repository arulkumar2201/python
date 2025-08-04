'''import socket

s=socket.socket()
s.connect(('localhost',3000))
s.send(b"hi mikasa c)'''


import socket
s=socket.socket()
s.connect(('localhost',1234))
s.send(b"hi mikasa")