import os


def bfs(rows, r, c):  # wall-padded flat grid, no bounds checks
    w = c + 2
    grid = bytearray(b"#" * w)
    start = goal = -1
    for row in rows:
        grid += b"#"
        base = len(grid)
        grid += row + b"#"
        if b"S" in row:
            start = base + row.find(b"S")
        if b"E" in row:
            goal = base + row.find(b"E")
    grid += b"#" * w
    dist = [-1] * len(grid)
    dist[start] = 0
    queue, head = [start], 0
    while head < len(queue):
        u = queue[head]
        head += 1
        for v in (u - 1, u + 1, u - w, u + w):
            if grid[v] != 35 and dist[v] < 0:
                if v == goal:
                    return dist[u] + 1
                dist[v] = dist[u] + 1
                queue.append(v)
    return -1


def solve(data):
    lines = data.split(b"\n")
    t, i, out = int(lines[0]), 1, []
    for _ in range(t):
        r, c = map(int, lines[i].split())
        i += 1
        out.append(str(bfs(lines[i:i + r], r, c)))
        i += r
    return "\n".join(out) + "\n"


def main():
    src = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    dst = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(dst, exist_ok=True)
    for name in os.listdir(src):
        if name.endswith(".in"):
            with open(os.path.join(src, name), "rb") as fh:
                text = solve(fh.read())
            with open(os.path.join(dst, name[:-3] + ".out"), "w") as fh:
                fh.write(text)


if __name__ == "__main__":
    main()
