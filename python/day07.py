#!/usr/bin/env python3

import sys


def parse(lines):
    instrs = {}
    for line in lines:
        if 'is at' in line:
            left, right = line.strip().split('is at')
            key = left.strip()
            coords = tuple(int(x, 10) for x in right.split(','))
            instrs[key] = ('at', coords)
        elif 'from' in line:
            left, right = line.strip().split('is')
            key = left.strip()
            left, right = right.split('from')
            coords = tuple(int(x, 10) for x in left.split(','))
            target = right.strip()
            instrs[key] = ('from', coords, target)
        else: # between
            left, right = line.strip().split('is between')
            key = left.strip()
            left, right = right.strip().split('and')
            instrs[key] = ('between', left.strip(), right.strip())
    return instrs


pos_cache = {}
def locate(target, instrs):
    if target in pos_cache:
        return pos_cache[target]

    instr, *args = instrs[target]
    if instr == 'at':
        coords = args[0]
        pos_cache[target] = coords
        return coords
    elif instr == 'from':
        (dx, dy), other_target = args
        x, y = locate(other_target, instrs)
        coords = (x + dx, y + dy)
        pos_cache[target] = coords
        return coords
    else:
        target_a, target_b = args
        ax, ay = locate(target_a, instrs)
        bx, by = locate(target_b, instrs)
        dx, dy = bx - ax, by - ay
        coords = (ax + (dx//2), ay + (dy//2))
        pos_cache[target] = coords
        return coords


def part1(lines):
    instrs = parse(lines)
    return locate('SHOVEL', instrs)


def part2(lines):
    pass


def main():
    lines = sys.stdin.read().strip().split("\n")
    print("Part1: {}".format(part1(lines)))
    print("Part2: {}".format(part2(lines)))


if __name__ == "__main__":
    main()

