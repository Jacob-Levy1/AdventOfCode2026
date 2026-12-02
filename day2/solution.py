"""
Solution for Day 2 of Advent of Code 2026.
Made by Jacob L on 2026-12-02 09:13:03.
"""

from collections import Counter

with open("day2/data.txt") as f:
    data = f.read()


def main_part1():
    order = "roygbv"
    n = 0
    total = 0
    for c in data.strip():
        total += (order.find(c) - n) % 6 or 6
        n = order.find(c)
    print(total)


def main_part2():
    order = "roygbv"
    counts = Counter(data.strip())
    n = 0
    total = 0

    for _ in range(len(data.strip())):
        best_char = max(
            (c for c, count in counts.items() if count > 0),
            key=lambda c: (order.find(c) - n) % 6 or 6,
        )
        total += (order.find(best_char) - n) % 6 or 6
        n = order.find(best_char)
        counts[best_char] -= 1

    print(total)


def main():
    main_part1()
    main_part2()


if __name__ == "__main__":
    main()
