"""
Solution for Day 3 of Advent of Code 2026.
Made by Jacob L on 2026-12-03 09:07:38.
"""

with open("day3/data.txt") as f:
    data = f.read()

data = data.strip()
data = data.split("\n")
data = [list(x) for x in data]


def main_part1():
    total = 0
    rows = len(data)
    cols = len(data[0]) if rows > 0 else 0

    for y in range(rows):
        for x in range(cols):
            if data[y][x] == "#":  # Top-left
                i = 1
                while y + i < rows and x + i < cols:
                    if (
                        data[y][x + i] == "#"  # Top-right
                        and data[y + i][x] == "#"  # Bottom-left
                        and data[y + i][x + i] == "#"  # Bottom-right
                    ):
                        total += 1
                    i += 1

    print(total)


def main_part2():
    total = 0
    rows = len(data)
    cols = len(data[0]) if rows > 0 else 0

    for y in range(rows):
        for x in range(cols):
            if data[y][x] == "#":
                # (dy, dx) is the step from the topmost corner to the next corner clockwise
                # dy >= 0 and dx >= 1 guarantees every square is counted exactly once
                for dy in range(rows - y):
                    for dx in range(1, cols - x):
                        # Ensure the leftmost and bottommost corners stay inside the grid
                        if y + dy + dx >= rows or x - dy < 0:
                            continue

                        if (
                            data[y + dy][x + dx] == "#"
                            and data[y + dx][x - dy] == "#"
                            and data[y + dy + dx][x + dx - dy] == "#"
                        ):
                            total += 1

    print(total)


def main():
    main_part1()
    main_part2()


if __name__ == "__main__":
    main()
