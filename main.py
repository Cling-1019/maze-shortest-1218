"""Maze shortest-path solver: bidirectional BFS expanding the smaller frontier.

Each maze is padded with a wall border into a flat bytearray, so a
step is +-1 or +-width with no bounds checks and no row wrap. The
smaller frontier expands each round; distances live in two int
lists. Mazes are separated by one empty line.
"""

import os


def solve(rows):
    h = len(rows)
    w = len(rows[0]) + 2
    grid = bytearray(b"#" * w)
    start = goal = -1
    for r, row in enumerate(rows):
        base = len(grid)
        grid += b"#" + row.encode() + b"#"
        s = row.find("S")
        if s >= 0:
            start = base + 1 + s
        e = row.find("E")
        if e >= 0:
            goal = base + 1 + e
    grid += b"#" * w
    dist_a = [-1] * len(grid)  # distance from the start frontier
    dist_b = [-1] * len(grid)  # distance from the goal frontier
    dist_a[start] = 0
    dist_b[goal] = 0
    front_a = [start]
    front_b = [goal]
    while front_a and front_b:
        if len(front_a) > len(front_b):
            front_a, front_b = front_b, front_a
            dist_a, dist_b = dist_b, dist_a
        nxt = []
        for cell in front_a:
            d = dist_a[cell] + 1
            for nb in (cell - 1, cell + 1, cell - w, cell + w):
                if grid[nb] == 35 or dist_a[nb] >= 0:
                    continue
                if dist_b[nb] >= 0:
                    return d + dist_b[nb]
                dist_a[nb] = d
                nxt.append(nb)
        front_a = nxt
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in sorted(os.listdir(in_dir)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(in_dir, name)) as f:
            text = f.read()
        answers = [str(solve(block.split("\n")))
                   for block in text.strip("\n").split("\n\n")]
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
            f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
