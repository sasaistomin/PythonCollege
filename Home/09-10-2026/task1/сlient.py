import socket, threading

s = socket.create_connection(("127.0.0.1", 5001))
threading.Thread(target=lambda: [print(d.decode(), end="") for d in iter(lambda: s.recv(1024), b"")], daemon=True).start()
while True:
    s.sendall((input() + "\n").encode())