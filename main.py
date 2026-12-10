import os


def shortest(rows, r, c):
    # Flatten with a wall border: neighbours are +-1 and +-width,
    # so the BFS below needs no bounds checks at all.
    w = c + 2
    grid = bytearray(b"#" * w)
    start = goal = -1
    for row in rows:
        grid += b"#"
        base = len(grid)
        grid += row
        grid += b"#"
        s = row.find(b"S")
        if s != -1:
            start = base + s
        e = row.find(b"E")
        if e != -1:
            goal = base + e
    grid += b"#" * w

    dist = [-1] * len(grid)
    dist[start] = 0
    queue = [start]
    head = 0
    while head < len(queue):
        u = queue[head]
        head += 1
        du = dist[u] + 1
        for v in (u - 1, u + 1, u - w, u + w):
            if grid[v] != 35 and dist[v] < 0:  # 35 is '#'
                if v == goal:
                    return du
                dist[v] = du
                queue.append(v)
    return -1


def solve(data: bytes) -> str:
    lines = data.split(b"\n")
    t = int(lines[0])
    out = []
    i = 1
    for _ in range(t):
        r, c = map(int, lines[i].split())
        i += 1
        out.append(str(shortest(lines[i:i + r], r, c)))
        i += r
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            with open(os.path.join(in_dir, name), "rb") as fh:
                result = solve(fh.read())
            with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
                fh.write(result)


if __name__ == "__main__":
    main()
