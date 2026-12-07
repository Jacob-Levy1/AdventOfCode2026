"""Solution for Day 5 of Advent of Code 2026. Made by Jacob L on 2026-12-07 09:03:27."""

with open("day5/data.txt") as f:
    data = f.read().strip().split()


def parse_button(btn_str):
    btn = btn_str.strip("[]")

    if btn == "oct":
        return lambda x: int(oct(x)[2:])
    elif btn == "bksp":
        return lambda x: x // 10
    elif "->" in btn:
        a, b = btn.split("->")
        return lambda x: int(str(x).replace(a, b))
    elif btn.startswith("*"):
        a = int(btn[1:])
        return lambda x: x * a
    elif btn.startswith("/"):
        a = int(btn[1:])
        return lambda x: x // a
    else:
        return lambda x: int(btn) if x == 0 else int(str(x) + btn)


def find_reachable(buttons, max_presses=None, max_val=None):
    reachable = {0}
    frontier = {0}
    presses = 0

    while frontier and (max_presses is None or presses < max_presses):
        next_frontier = set()
        for val in frontier:
            for press in buttons:
                new_val = press(val)
                if max_val is not None and new_val > max_val:
                    continue
                if new_val not in reachable:
                    reachable.add(new_val)
                    next_frontier.add(new_val)
        frontier = next_frontier
        presses += 1

    return reachable


def main_part1():
    buttons = [parse_button(b) for b in data]
    reachable = find_reachable(buttons, max_presses=3)
    print(sum(reachable))


def main_part2():
    buttons = [parse_button(b) for b in data]
    reachable = find_reachable(buttons, max_val=9999)
    print(sum(reachable))


def main():
    main_part1()
    main_part2()


if __name__ == "__main__":
    main()
