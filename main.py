"""Maze shortest path: flat byte grid with level-by-level BFS.

Mazes are separated by one empty line. For each, print the fewest
4-directional moves from S to E, or -1 if unreachable. The grid is
kept as one bytes object (newlines removed); visited is a bytearray
so every cell is visited at most once. Reads /input/<id>.in, writes
one answer per line to /output/<id>.out.
"""
import os
from collections import deque


def solve_block(block):
    rows = block.split(b"\n")
    cols = len(rows[0])
    grid = b"".join(rows)
    start = grid.index(83)   # 'S'
    goal = grid.index(69)    # 'E'
    if start == goal:
        return 0
    visited = bytearray(len(grid))
    visited[start] = 1
    frontier = deque([start])
    dist = 0
    wall = 35  # '#'
    while frontier:
        dist += 1
        for _ in range(len(frontier)):
            i = frontier.popleft()
            col = i % cols
            # left / right, guarded against row wrap
            if col > 0:
                j = i - 1
                if not visited[j] and grid[j] != wall:
                    if j == goal:
                        return dist
                    visited[j] = 1
                    frontier.append(j)
            if col + 1 < cols:
                j = i + 1
                if not visited[j] and grid[j] != wall:
                    if j == goal:
                        return dist
                    visited[j] = 1
                    frontier.append(j)
            j = i - cols
            if j >= 0 and not visited[j] and grid[j] != wall:
                if j == goal:
                    return dist
                visited[j] = 1
                frontier.append(j)
            j = i + cols
            if j < len(grid) and not visited[j] and grid[j] != wall:
                if j == goal:
                    return dist
                visited[j] = 1
                frontier.append(j)
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = sorted(os.listdir(in_dir))[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read().strip(b"\n")
    answers = [str(solve_block(block)) for block in data.split(b"\n\n") if block]
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
