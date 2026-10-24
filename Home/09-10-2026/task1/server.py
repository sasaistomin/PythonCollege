import socket, threading

conns, invites, games = {}, {}, {}


def send(n, t):
    try:
        conns[n].sendall((t + "\n").encode())
    except (OSError, KeyError):
        pass


def show(g):
    c = [x if x != " " else str(i + 1) for i, x in enumerate(g["b"])]
    return "\n".join(" ".join(c[i:i + 3]) for i in (0, 3, 6))


def turn(g):
    return (9 - g["b"].count(" ")) % 2


def tell(g):
    for k, n in enumerate(g["p"]):
        send(n, show(g) + ("\nYour turn" if turn(g) == k else "\nOpponent's turn"))


def end(g, win, why):
    for n in g["p"]:
        games.pop(n, None)
        send(n, f"{show(g)}\n{why} " + ("Draw." if not win else "You won!" if win == n else "You lost.") + "\nRematch: invite <name>")


def handle(me, line):
    w = line.split() or [""]
    g = games.get(me)
    if w[0] == "invite" and len(w) > 1 and w[1] in conns and w[1] != me and w[1] not in games:
        invites[w[1]] = me
        send(w[1], f"{me} invites you to play. yes/no?")
    elif w[0] in ("yes", "no") and me in invites:
        o = invites.pop(me)
        if w[0] == "no":
            send(o, "Declined")
        else:
            g = {"b": [" "] * 9, "p": [o, me]}
            games[o] = games[me] = g
            tell(g)
    elif w[0].isdigit() and g:
        i, k, b = int(w[0]) - 1, g["p"].index(me), g["b"]
        if turn(g) != k or not 0 <= i < 9 or b[i] != " ":
            send(me, "Invalid move")
            return
        b[i] = "XO"[k]
        if any(b[x] == b[y] == b[z] != " " for x, y, z in [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]):
            end(g, me, "Three in a row!")
        elif " " not in b:
            end(g, None, "Board is full.")
        else:
            tell(g)
    elif w[0] == "quit" and g:
        end(g, g["p"][1 - g["p"].index(me)], me + " quit the game.")


def serve(c):
    f = c.makefile(encoding="utf-8")
    c.sendall("Name: ".encode())
    me = f.readline().strip()
    if not me or me in conns:
        return
    conns[me] = c
    send(me, "Commands: invite <name>, yes, no, 1-9, quit")
    try:
        for line in f:
            handle(me, line)
    finally:
        handle(me, "quit")
        invites.pop(me, None)
        del conns[me]


srv = socket.create_server(("", 5001))
while True:
    threading.Thread(target=serve, args=(srv.accept()[0],)).start()