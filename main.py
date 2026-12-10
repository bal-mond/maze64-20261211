import os

# 64-Maze Blitz: fastest exact shortest-path solver.
# File protocol: read /input/<id>.in, write /output/<id>.out.
# stdin/stdout are not used.
#
# Speed design:
#  - whole input read as bytes, split once
#  - flat bytearray grid with a wall border (no (row, col) tuples,
#    no dicts, no sets in the hot loop)
#  - the grid byte itself doubles as the visited mark:
#      35 '#' wall, 46 '.' unvisited open, 1 visited from S, 2 from E
#  - bidirectional level BFS with two plain int lists, always
#    expanding the smaller frontier; a neighbour marked by the
#    other side closes the path at df + db steps
#  - answers joined once and written in a single write


def solve(g, s, e, w):
    g[s] = 1
    g[e] = 2
    cf = [s]
    cb = [e]
    df = 0
    db = 0
    while cf and cb:
        if len(cf) <= len(cb):
            df += 1
            nxt = []
            ap = nxt.append
            for u in cf:
                v = u - 1
                c = g[v]
                if c == 46:
                    g[v] = 1
                    ap(v)
                elif c == 2:
                    return df + db
                v = u + 1
                c = g[v]
                if c == 46:
                    g[v] = 1
                    ap(v)
                elif c == 2:
                    return df + db
                v = u - w
                c = g[v]
                if c == 46:
                    g[v] = 1
                    ap(v)
                elif c == 2:
                    return df + db
                v = u + w
                c = g[v]
                if c == 46:
                    g[v] = 1
                    ap(v)
                elif c == 2:
                    return df + db
            cf = nxt
        else:
            db += 1
            nxt = []
            ap = nxt.append
            for u in cb:
                v = u - 1
                c = g[v]
                if c == 46:
                    g[v] = 2
                    ap(v)
                elif c == 1:
                    return df + db
                v = u + 1
                c = g[v]
                if c == 46:
                    g[v] = 2
                    ap(v)
                elif c == 1:
                    return df + db
                v = u - w
                c = g[v]
                if c == 46:
                    g[v] = 2
                    ap(v)
                elif c == 1:
                    return df + db
                v = u + w
                c = g[v]
                if c == 46:
                    g[v] = 2
                    ap(v)
                elif c == 1:
                    return df + db
            cb = nxt
    return -1


def main():
    names = os.listdir('/input')
    name = names[0]
    for f in names:
        if f.endswith('.in'):
            name = f
            break
    cid = name[:-3] if name.endswith('.in') else name
    with open('/input/' + name, 'rb') as fh:
        lines = fh.read().split(b'\n')
    t = int(lines[0])
    i = 1
    out = []
    ap = out.append
    for _ in range(t):
        parts = lines[i].split()
        i += 1
        r = int(parts[0])
        c = int(parts[1])
        w = c + 2
        g = bytearray(b'#') * ((r + 2) * w)
        s = -1
        e = -1
        for row in range(r):
            line = lines[i]
            i += 1
            base = (row + 1) * w + 1
            g[base:base + c] = line
            j = line.find(b'S')
            if j >= 0:
                s = base + j
            j = line.find(b'E')
            if j >= 0:
                e = base + j
        ap(str(solve(g, s, e, w)))
    with open('/output/' + cid + '.out', 'wb') as fh:
        fh.write(('\n'.join(out) + '\n').encode())


main()
