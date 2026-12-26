#!/usr/bin/env python3
import socket, sys, os
s = socket.socket(socket.AF_UNIX); s.connect(os.path.expanduser('~/outleannode/tools/lspd.sock'))
s.sendall((os.path.abspath(sys.argv[1]) + '\n').encode())
buf = b''
while True:
    d = s.recv(65536)
    if not d: break
    buf += d
print(buf.decode())
