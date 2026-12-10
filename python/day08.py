#!/usr/bin/env python3

import sys
from math import sqrt


def parse(lines):
    seed, start, length = None, None, None
    for line in lines:
        line = line.strip()
        left, right = line.split(':')
        if 'Seed' in line:
            seed = right.strip()
        elif 'start' in line:
            start = int(right.strip(), 10)
        elif 'length' in line:
            length = int(right.strip(), 10)
    return seed, start, length


def part1(lines):
    seed, start, length = parse(lines)
    target_len = start + length

    s = list(seed)

    i = 0
    n = 1
    while len(s) < target_len:
        for j in range(n-1, -1, -1):
            s.append(s[(i + j)])
        i += 1
        n += 1
    return ''.join(s[start-1:start+length-1])


def solve(seed, idx):
    N = len(seed)
    if idx < N:
        return seed[idx]
    t = idx - N
    g = int((-1 + sqrt(1 + 8 * t)) // 2)
    start = int((g + 1) * (g / 2))
    end = start + g + 1
    offset = end - t - 1
    return solve(seed, g + offset)


def part2(lines):
    seed, start, length = parse(lines)
    target = 100000000000000 + start - 1
    return ''.join(solve(seed, i) for i in range(target, target + length))


def main():
    lines = sys.stdin.read().strip().split("\n")
    print("Part1: {}".format(part1(lines)))
    print("Part2: {}".format(part2(lines)))


if __name__ == "__main__":
    main()

