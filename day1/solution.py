"""
Solution for Day 1 of Advent of Code 2026.
Made by Jacob L on 2026-12-01 09:17:15.
"""

from collections import Counter
import math

with open("day1/data.txt") as f:
    data = f.read()

data = data.split("\n")
data = [int(d) for d in data if d != ""]


def main_part1():
    top_3_counts = [num for num, _ in Counter(data).most_common(3)]
    print(" * ".join(str(n) for n in top_3_counts))
    print(math.prod(top_3_counts))


def main_part2():
    top_3_counts = [num for num, _ in Counter(data).most_common()[-3:]]
    print(" * ".join(str(n) for n in top_3_counts))
    print(math.prod(top_3_counts))


def main():
    main_part1()
    main_part2()


if __name__ == "__main__":
    main()
