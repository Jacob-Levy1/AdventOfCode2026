"""
Solution for Day 4 of Advent of Code 2026.
Made by Jacob L on 2026-12-04 16:28:29.
"""

with open("day4/data.txt") as f:
    data = f.read().strip()


def main_part1():
    total = 0
    for line in data.split("\n"):
        n = len(line)
        for period in range(1, n + 1):
            v = True
            for o in range(period):
                k = {c for c in line[o::period] if c != "?"}
                if len(k) > 1:
                    v = False
                    break
            if v:
                total += period
                break
    print(total)


def main_part2():
    barcode = data.replace("\n", "").strip()
    n = len(barcode)
    for period in range(1, n + 1):
        valid = True
        for offset in range(period):
            expected = None
            for i in range(offset, n, period):
                ch = barcode[i]
                if ch != "?":
                    if expected is None:
                        expected = ch
                    elif ch != expected:
                        valid = False
                        break
            if not valid:
                break
        if valid:
            print(period)
            return


def main():
    main_part1()
    main_part2()


if __name__ == "__main__":
    main()
