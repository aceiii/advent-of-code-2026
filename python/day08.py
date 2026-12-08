#!/usr/bin/env python3

import sys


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
    print(''.join(s))
    while len(s) < target_len:
        for j in range(n-1, -1, -1):
            s.append(s[(i + j)])
        print(''.join(s))
        i += 1
        n += 1
    print(''.join(s))
    return ''.join(s[start-1:start+length-1])


def part2(lines):
    pass


def main():
    lines = sys.stdin.read().strip().split("\n")
    print("Part1: {}".format(part1(lines)))
    print("Part2: {}".format(part2(lines)))


if __name__ == "__main__":
    main()

