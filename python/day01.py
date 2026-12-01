#!/usr/bin/env python3

import sys
from collections import defaultdict
from operator import itemgetter


def part1(lines):
    counts = defaultdict(lambda: 0)
    for line in lines:
        num = int(line, 10)
        counts[num] += 1

    a, b, c = sorted(counts.items(), key=itemgetter(1), reverse=True)[:3]
    ans = a[0] * b[0] * c[0]
    return ans


def part2(lines):
    counts = defaultdict(lambda: 0)
    for line in lines:
        num = int(line, 10)
        counts[num] += 1

    a, b, c = sorted(counts.items(), key=itemgetter(1), reverse=False)[:3]
    ans = a[0] * b[0] * c[0]
    return ans


def main():
    lines = sys.stdin.read().strip().split("\n")
    print("Part1: {}".format(part1(lines)))
    print("Part2: {}".format(part2(lines)))


if __name__ == "__main__":
    main()

