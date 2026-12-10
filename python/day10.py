#!/usr/bin/env python3

import sys
from collections import defaultdict
from math import prod
from itertools import permutations


def neighbours(pos, dims):
    w, h = dims
    px, py = pos
    for dx, dy in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
        x = px + dx
        y = py + dy
        if x >= 0 and x <= w and y >= 0 and y <= h:
            yield (x, y)


def enumerate_tiles(tiles, dims):
    w, h = dims
    for y in range(h):
        for x in range(w):
            pos = (x, y)
            yield pos, tiles[pos]


def parse_map(lines):
    h = len(lines)
    w = len(lines[0].strip())
    dims = (w, h)
    tiles = {}
    edges = defaultdict(lambda: set())
    robots = []
    shelters = []
    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            pos = (x,y)
            tiles[pos] = '#' if c == '#' else '.'
            if c == '@':
                robots.append(pos)
            elif c == 'S':
                shelters.append(pos)

    for pos, c in tiles.items():
        if c == '.':
            for npos in neighbours(pos, dims):
                if tiles[npos] == '.':
                    edges[pos].add(npos)

    return (dims, tiles, edges, robots, shelters)


def parse(lines):
    grouped_lines = '\n'.join(lines).split('\n\n')
    return [parse_map(m.split('\n')) for m in grouped_lines]


def shortest_distance(robot, shelter, dims, tiles, edges):
    q = []
    q.append((0, robot))
    visited = set()
    while q:
        dist, pos = q.pop(0)
        if pos in visited:
            continue

        visited.add(pos)
        for npos in edges[pos]:
            if npos == shelter:
                return dist + 1
            q.append((dist + 1, npos))


def solve_fewest_instructions(dims, tiles, edges, robots, shelters):
    paths_matrix = [[shortest_distance(r, s, dims, tiles, edges) for s in shelters] for r in robots]
    distances = []
    for perm in permutations(range(len(shelters)), len(robots)):
        dist = [paths_matrix[r][p] for r, p in enumerate(perm)]
        if all(dist):
            return sum(dist)
    return min(distances)

def part1(lines):
    maps = parse(lines)
    return prod(solve_fewest_instructions(*m) for m in maps)


def part2(lines):
    pass


def main():
    lines = sys.stdin.read().strip().split("\n")
    print("Part1: {}".format(part1(lines)))
    print("Part2: {}".format(part2(lines)))


if __name__ == "__main__":
    main()

