#!/usr/bin/env python3

import sys
from collections import defaultdict


def next_matching_waypoint(current, pattern, waypoint):
    current += 1
    while pattern[current % len(pattern)] != waypoint:
        current += 1
    return current


def part1(lines):
    pattern = 'roygbv'
    current = 0
    waypoints = lines[0].strip()
    for waypoint in waypoints:
        current = next_matching_waypoint(current, pattern, waypoint)
    return current


def next_furthest_waypoint(current, pattern, counts):
    if not any(counts.values()):
        return None

    start = pattern.find(current)
    idx = start - 1
    while idx != start:
        if counts[pattern[idx]] > 0:
            return pattern[idx]
        idx -= 1
    return None


def part2(lines):
    pattern = 'roygbv'
    current = 'r'
    waypoints = lines[0].strip()
    counts = defaultdict(lambda: 0)
    for waypoint in waypoints:
        counts[waypoint] += 1
    order = []
    dist = 0
    while any(counts.values()):
        if counts[current] > 0:
            counts[current] -= 1
            order.append(current)
            dist = next_matching_waypoint(dist, pattern, current)
        else:
            current = next_furthest_waypoint(current, pattern, counts)
    return dist


def main():
    lines = sys.stdin.read().strip().split("\n")
    print("Part1: {}".format(part1(lines)))
    print("Part2: {}".format(part2(lines)))


if __name__ == "__main__":
    main()

