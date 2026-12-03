#!/usr/bin/env python3

import sys
from itertools import permutations


def parse_map(lines):
    h = len(lines)
    w = len(lines[0])

    trees = {}
    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            pos = (x, y)
            trees[pos] = True if c == '#' else False

    return (w, h), trees


def is_square(top_left, bottom_right):
    x1, y1 = top_left
    x2, y2 = bottom_right
    h = y2 - y1
    w = x2 - x1
    return h == w


def is_tree_square(top_left, bottom_right, trees):
    x1, y1 = top_left
    x2, y2 = bottom_right
    top_right = (x2, y1)
    bottom_left = (x1, y2)
    h = y2 - y1
    w = x2 - x1
    return h == w and trees[top_left] and trees[top_right] and trees[bottom_left] and trees[bottom_right]


def grid_tiles(start, end):
    sx, sy = start
    ex, ey = end

    for y in range(sy, ey):
        for x in range(sx, ex):
            yield (x, y)


def part1(lines):
    (w, h), trees = parse_map(lines)
    count = 0

    for top_left in grid_tiles((0, 0), (w-1, h-1)):
        x, y = top_left
        for bottom_right in grid_tiles((x+1, y+1), (w, h)):
            if not is_square(top_left, bottom_right):
                continue
            if is_tree_square(top_left, bottom_right, trees):
                #print(top_left, bottom_right)
                count += 1

    return count


def is_rotated_tree_square(t1, t2, trees):
    x1, y1 = t1
    x2, y2 = t2
    dx = x2 - x1
    dy = y2 - y1

    t3 = (x1 - dy, y1 + dx)
    t4 = (x1 - dy + dx, y1 + dx + dy)

    if t3 in trees and trees[t3] and t4 in trees and trees[t4]:
        return tuple(sorted([t1, t2, t3, t4]))

    return None


def part2(lines):
    (w, h), trees = parse_map(lines)
    only_trees = [k for k,v in trees.items() if v]
    found = set()
    for t1, t2 in permutations(only_trees, 2):
        f = is_rotated_tree_square(t1, t2, trees)
        if f:
            found.add(f)
    return len(found)


def main():
    lines = sys.stdin.read().strip().split("\n")
    print("Part1: {}".format(part1(lines)))
    print("Part2: {}".format(part2(lines)))


if __name__ == "__main__":
    main()

