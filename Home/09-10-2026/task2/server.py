import socket, threading

conns, offers = {}, {}


def send(n, t):
    conns[n].sendall((t + "\n").encode())


def serve(c):
    f = c.makefile("rb")
    c.sendall("Name: ".encode())
    me = f.readline().decode().strip()
    conns[me] = c
    send(me, "Commands: send <name> <file>, yes, no")
    for line in f:
        w = line.decode().split() or [""]
        if w[0] == "send" and len(w) == 4 and w[1] in conns:
            to, name, size = w[1], w[2], int(w[3])
            offers[to] = e = [threading.Event(), False]
            send(to, f"{me} wants to send {name} ({size} bytes). yes/no?")
            e[0].wait()
            if e[1]:
                send(me, "GO")
                conns[to].sendall(f"FILE {name} {size}\n".encode() + f.read(size))
                send(me, "File delivered!")
            else:
                send(me, "Declined")
        elif w[0] in ("yes", "no") and me in offers:
            e = offers.pop(me)
            e[1] = w[0] == "yes"
            e[0].set()
    del conns[me]


srv = socket.create_server(("", 5002))
while True:
    threading.Thread(target=serve, args=(srv.accept()[0],)).start()