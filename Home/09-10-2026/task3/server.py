import socket, threading

users, online = {}, {}


def say(t):
    for c in list(online.values()):
        try:
            c.sendall((t + "\n").encode())
        except OSError:
            pass


def serve(c):
    f = c.makefile(encoding="utf-8")
    c.sendall("Login (new login = register): ".encode())
    login = f.readline().strip()
    c.sendall("Password: ".encode())
    pw = f.readline().strip()
    if users.setdefault(login, pw) != pw or login in online:
        c.sendall("Login failed\n".encode())
        return
    online[login] = c
    say(f"* {login} joined")
    try:
        for line in f:
            say(f"{login}: {line.strip()}")
    finally:
        del online[login]
        say(f"* {login} left")


srv = socket.create_server(("", 5003))
while True:
    threading.Thread(target=serve, args=(srv.accept()[0],)).start()