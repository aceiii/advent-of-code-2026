#!/usr/bin/env python3

import sys
from collections import defaultdict
from operator import itemgetter
from math import sqrt


def parse(lines):
    lights = set()
    connections = defaultdict(lambda: set())
    for line in lines:
        left, right = line.strip().split('-')
        a = int(left, 10)
        lights.add(a)
        for b in right.split(','):
            b = int(b, 10)
            lights.add(b)
            connections[a].add(b)
            connections[b].add(a)

    return lights, dict(connections)


def shortest_path(a, b, conns):
    if a == b:
        return 0

    visited = set()
    q = []
    q.append((0, a))
    while q:
        count, light = q.pop(0)
        if light in visited:
            continue
        visited.add(light)
        for conn in conns[light]:
            if conn == b:
                return count + 1
            else:
                q.append((count + 1, conn))


def part1(lines):
    lights, conns = parse(lines)
    n = int(sqrt(len(lights)))
    corner = [c[0] for c in sorted([(k, len(v)) for k,v in conns.items()], key=itemgetter(1))[:4]]
    for light in lights:
        a = shortest_path(light, corner[0], conns)
        b = shortest_path(light, corner[1], conns)
        c = shortest_path(light, corner[2], conns)
        d = shortest_path(light, corner[3], conns)
        if a == b and a == c and a == d:
            return light


def part2(lines):
    pass


def main():
    lines = sys.stdin.read().strip().split("\n")
    print("Part1: {}".format(part1(lines)))
    print("Part2: {}".format(part2(lines)))


if __name__ == "__main__":
    main()

