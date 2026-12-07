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


def rotate_coords(pos, center):
    x, y = pos
    return (y, -(x - center) + center)


def flip_coords(pos, center):
    x, y = pos
    nx = -(x - center) + center
    return nx, y


def dist_to(a, b):
    ax, ay = a
    bx, by = b
    dx = abs(bx - ax)
    dy = abs(by - ay)
    return dx + dy


def part2(lines):
    lights, conns = parse(lines)
    n = int(sqrt(len(lights)))
    corner = [c[0] for c in sorted([(k, len(v)) for k,v in conns.items()], key=itemgetter(1))[:4]]

    top_left = corner[0]
    top_right, bottom_left, bottom_right = [k for k,v in sorted(((l, shortest_path(top_left, l, conns)) for l in corner[1:]), key=itemgetter(1))]

    pos_map = {}
    for y in range(n):
        for x in range(n):
            pos = (x, y)
            a = dist_to((0, 0), pos)
            b = dist_to((n-1, 0), pos)
            c = dist_to((0, n-1), pos)
            d = dist_to((n-1, n-1), pos)
            pos_map[(a, b, c, d)] = pos

    coords = {}
    for light in lights:
        if light not in [1,2,3,2026]:
            continue
        a = shortest_path(light, top_left, conns)
        b = shortest_path(light, top_right, conns)
        c = shortest_path(light, bottom_left, conns)
        d = shortest_path(light, bottom_right, conns)
        coords[light] = pos_map[(a, b, c, d)]

    target_coords = {}
    target_coords[1] = (47, 30)
    target_coords[2] = (29, 59)
    target_coords[3] = (56, 35)

    for _ in range(2):
        for _ in range(4):
            tx, ty = target_coords[1]
            x, y = coords[1]
            dx, dy = tx - x, ty - y

            offset = {}
            for k in target_coords.keys():
                x, y = coords[k]
                offset[k] = (x + dx, y + dy)

            if offset == target_coords:
                x, y = coords[2026]
                return (x + dx, y + dy)

            coords = {k:rotate_coords(v, n//2) for k,v in coords.items()}
        coords = {k:flip_coords(v, n//2) for k,v in coords.items()}


def main():
    lines = sys.stdin.read().strip().split("\n")
    print("Part1: {}".format(part1(lines)))
    print("Part2: {}".format(part2(lines)))


if __name__ == "__main__":
    main()

