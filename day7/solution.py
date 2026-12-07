"""
Solution for Day 7 of Advent of Code 2026.
Made by Jacob L on 2026-12-07 09:03:28.
"""

import re
import numpy as np

with open("day7/data.txt") as f:
    data = f.read().strip()


def parse_instructions(raw_data: str) -> dict:
    rules = {}
    for line in raw_data.splitlines():
        if not line.strip():
            continue
        if m := re.match(r"^([A-Z]+) is at (-?\d+),(-?\d+)$", line):
            name, x, y = m.groups()
            rules[name] = ("AT", int(x), int(y))
        elif m := re.match(r"^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$", line):
            name, dx, dy, src = m.groups()
            rules[name] = ("FROM", int(dx), int(dy), src)
        elif m := re.match(r"^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$", line):
            name, a, b = m.groups()
            rules[name] = ("BETWEEN", a, b)
    return rules


def resolve(
    name: str, rules: dict, memo: dict, visiting: set | None = None
) -> tuple[int, int] | None:
    if name in memo:
        return memo[name]
    if name not in rules:
        return None
    if visiting is None:
        visiting = set()
    if name in visiting:
        return None  # Cycle detected (e.g., G <-> H)
    visiting.add(name)
    rule = rules[name]
    kind = rule[0]
    res = None
    if kind == "AT":
        _, x, y = rule
        res = (x, y)
    elif kind == "FROM":
        _, dx, dy, src = rule
        if (s := resolve(src, rules, memo, visiting)) is not None:
            res = (s[0] + dx, s[1] + dy)
    elif kind == "BETWEEN":
        _, a, b = rule
        pa = resolve(a, rules, memo, visiting)
        pb = resolve(b, rules, memo, visiting)
        if pa is not None and pb is not None:
            res = ((pa[0] + pb[0]) // 2, (pa[1] + pb[1]) // 2)
    visiting.remove(name)
    memo[name] = res
    return res


def main_part1():
    rules = parse_instructions(data)
    x, y = resolve("SHOVEL", rules, {})
    print(f"{x},{y}")


def main_part2():
    rules = parse_instructions(data)

    # 1. Resolve direct DAG nodes (Part 1 / non-X points)
    dag_memo = {}
    for name in rules:
        resolve(name, rules, dag_memo)
    dag_resolved = {k for k, v in dag_memo.items() if v is not None}

    # 2. Collect ALL node names (both defined and referenced-only like WPFVPJ)
    all_names_set = set(rules.keys())
    for r in rules.values():
        if r[0] == "FROM":
            all_names_set.add(r[3])
        elif r[0] == "BETWEEN":
            all_names_set.update([r[1], r[2]])

    names = sorted(all_names_set)
    idx = {name: i for i, name in enumerate(names)}
    m = len(rules)
    n = len(names)

    A = np.zeros((m, n), dtype=float)
    bx = np.zeros(m, dtype=float)
    by = np.zeros(m, dtype=float)

    for row, (name, r) in enumerate(rules.items()):
        if r[0] == "AT":
            A[row, idx[name]] = 1.0
            bx[row], by[row] = r[1], r[2]
        elif r[0] == "FROM":
            A[row, idx[name]], A[row, idx[r[3]]] = 1.0, -1.0
            bx[row], by[row] = r[1], r[2]
        elif r[0] == "BETWEEN":
            A[row, idx[name]], A[row, idx[r[1]]], A[row, idx[r[2]]] = 2.0, -1.0, -1.0

    # Solve via pseudoinverse and keep every variable that is uniquely determined
    pinv_A = np.linalg.pinv(A, rcond=1e-10)
    proj = pinv_A @ A
    sx = pinv_A @ bx
    sy = pinv_A @ by

    all_resolved = {}
    for i, name in enumerate(names):
        # Variable i is uniquely determined iff row i of (pinv(A) @ A) equals unit vector e_i
        if abs(proj[i, i] - 1.0) < 1e-6 and np.sum(np.abs(proj[i])) - 1.0 < 1e-6:
            all_resolved[name] = (round(float(sx[i])), round(float(sy[i])))

    # 3. Isolate the giant X points (solved by linear system, not DAG) and find its center
    x_pts = [v for k, v in all_resolved.items() if k not in dag_resolved]
    if not x_pts:
        x_pts = list(all_resolved.values())

    pts = np.array(x_pts, dtype=float)
    center = np.median(pts, axis=0)
    rel = pts - center
    arm1 = pts[(rel[:, 0] * rel[:, 1] > 0) & (np.abs(rel[:, 0]) > 50)]
    arm2 = pts[(rel[:, 0] * rel[:, 1] < 0) & (np.abs(rel[:, 0]) > 50)]

    def fit_line(p):
        mean_p = p.mean(axis=0)
        _, _, vh = np.linalg.svd(p - mean_p)
        normal = vh[-1]
        return normal[0], normal[1], np.dot(normal, mean_p)

    a1, b1, c1 = fit_line(arm1)
    a2, b2, c2 = fit_line(arm2)
    ix, iy = np.linalg.solve([[a1, b1], [a2, b2]], [c1, c2])

    ans = (round(float(ix)), round(float(iy)))
    for p in x_pts:
        if abs(p[0] - ix) <= 5 and abs(p[1] - iy) <= 5:
            ans = p
            break

    print(f"{ans[0]},{ans[1]}")


def main():
    main_part1()
    print("part 2 broken")
    main_part2()


if __name__ == "__main__":
    main()
