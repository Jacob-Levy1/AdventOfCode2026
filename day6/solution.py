"""
Solution for Day 6 of Advent of Code 2026.
Made by Jacob L on 2026-12-07 09:03:27.
"""

from collections import defaultdict, deque
import math

with open("day6/data.txt") as f:
    data = f.read().strip()


def get_distances(graph, start):
    distances = {start: 0}
    queue = deque([start])
    while queue:
        curr = queue.popleft()
        for neighbor in graph[curr]:
            if neighbor not in distances:
                distances[neighbor] = distances[curr] + 1
                queue.append(neighbor)
    return distances


def main_part1():
    graph = defaultdict(set)
    for line in data.splitlines():
        node, neighbors = line.split("-")
        for n in neighbors.split(","):
            graph[node].add(n)
            graph[n].add(node)

    n = math.isqrt(len(graph))
    half_dist = n - 1

    corners = [node for node, adj in graph.items() if len(adj) == 2]
    c1 = corners[0]
    dist_c1 = get_distances(graph, c1)

    c2 = next(c for c in corners[1:] if dist_c1[c] == half_dist)
    dist_c2 = get_distances(graph, c2)

    center = next(
        node
        for node in graph
        if dist_c1[node] == half_dist and dist_c2[node] == half_dist
    )
    print(center)


def main_part2():
    graph = defaultdict(set)
    for line in data.splitlines():
        node, neighbors = line.split("-")
        for n in neighbors.split(","):
            graph[node].add(n)
            graph[n].add(node)

    n = math.isqrt(len(graph))
    grid = [[None] * n for _ in range(n)]
    placed = set()

    # 1. Place top-left corner and trace the top border (degree <= 3)
    start_corner = next(node for node, adj in graph.items() if len(adj) == 2)
    grid[0][0] = start_corner
    placed.add(start_corner)

    first_step = next(iter(graph[start_corner]))
    grid[0][1] = first_step
    placed.add(first_step)

    for c in range(2, n):
        prev = grid[0][c - 1]
        nxt = next(nb for nb in graph[prev] if nb not in placed and len(graph[nb]) <= 3)
        grid[0][c] = nxt
        placed.add(nxt)

    # 2. Fill remaining rows top-to-bottom
    for r in range(1, n):
        for c in range(n):
            above = grid[r - 1][c]
            nxt = next(nb for nb in graph[above] if nb not in placed)
            grid[r][c] = nxt
            placed.add(nxt)

    # Map each light ID to its canonical (r, c) position
    pos = {grid[r][c]: (r, c) for r in range(n) for c in range(n)}

    # All 8 dihedral symmetries (4 rotations x 2 reflections)
    symmetries = [
        lambda r, c: (r, c),
        lambda r, c: (c, -r),
        lambda r, c: (-r, -c),
        lambda r, c: (-c, r),
        lambda r, c: (r, -c),
        lambda r, c: (-r, c),
        lambda r, c: (c, r),
        lambda r, c: (-c, -r),
    ]

    anchors = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35),
    }

    for sym in symmetries:
        x1, y1 = sym(*pos["1"])
        dx = anchors["1"][0] - x1
        dy = anchors["1"][1] - y1

        if all(
            (sym(*pos[k])[0] + dx, sym(*pos[k])[1] + dy) == target
            for k, target in anchors.items()
        ):
            tx, ty = sym(*pos["2026"])
            print(f"{tx + dx},{ty + dy}")
            break


def main():
    main_part1()
    main_part2()


if __name__ == "__main__":
    main()
