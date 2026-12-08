"""
Solution for Day 8 of Advent of Code 2026.
Made by Jacob L on 2026-12-08 09:23:30.
"""

with open("day8/data.txt") as f:
    data = {
        key.strip(): value.strip()
        for key, value in (line.split(":", 1) for line in f if ":" in line)
    }


def main_part1():
    seed = data["Seed"]
    start = int(data["Password start"]) - 1
    length = int(data["Password length"])

    i = 1
    while len(seed) < start + length:
        seed += seed[i - 1 : 2 * i - 1][::-1]
        i += 1

    print(seed[start : start + length])


def main_part2_inf_compute():
    seed = data["Seed"]
    start = int(data["Password start"]) - 1 + 100000000000000
    length = int(data["Password length"])

    i = 1
    print("\n")
    while len(seed) < start + length:
        seed += seed[i - 1 : 2 * i - 1][::-1]
        i += 1
        print(f"{len(seed) / (start + length) * 100:.8f}%", end="\r")

    print(seed[start : start + length])


import math


def get_char_at(idx: int, initial_seed: str) -> str:
    base_len = len(initial_seed)

    while idx >= base_len:
        # Find the step `i` that produced index `idx`
        # We need the smallest i >= 1 such that base_len + i*(i+1)//2 > idx
        diff = idx - base_len
        i = math.isqrt(2 * diff)
        while i * (i + 1) // 2 <= diff:
            i += 1

        # Length of seed right before step `i` ran
        prev_len = base_len + (i - 1) * i // 2

        # Offset within the newly appended reversed chunk (0 to i-1)
        offset = idx - prev_len

        # Map back to the source slice seed[i - 1 : 2 * i - 1][::-1]
        # The reversed slice starts at index (2 * i - 2) and goes backwards
        idx = (2 * i - 2) - offset

    return initial_seed[idx]


def main_part2():
    seed = data["Seed"]
    start = int(data["Password start"]) - 1 + 100_000_000_000_000
    length = int(data["Password length"])

    password = "".join(get_char_at(start + k, seed) for k in range(length))
    print(password)


def main():
    main_part1()
    main_part2()


if __name__ == "__main__":
    main()
