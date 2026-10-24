import socket, threading

s = socket.create_connection(("127.0.0.1", 5002))
f = s.makefile("rb")
data = b""


def recv():
    while line := f.readline():
        w = line.decode().split()
        if w and w[0] == "FILE":
            open("got_" + w[1], "wb").write(f.read(int(w[2])))
            print("Saved: got_" + w[1])
        elif w == ["GO"]:
            s.sendall(data)
        else:
            print(line.decode(), end="")


threading.Thread(target=recv, daemon=True).start()
while True:
    t = input()
    if t.startswith("send "):
        _, to, path = t.split(maxsplit=2)
        data = open(path, "rb").read()
        name = path.split("/")[-1].split("\\")[-1]
        t = f"send {to} {name} {len(data)}"
    s.sendall((t + "\n").encode())