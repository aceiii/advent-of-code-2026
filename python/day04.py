#!/usr/bin/env python3

import sys
from itertools import zip_longest


def all_instructions_match(chunks):
    for instrs in zip_longest(*chunks):
        s = set(i for i in instrs if i is not None and i in 'roygbv')
        if len(s) > 1:
            return False
    return True


def split_instruction_chunks(line, target_len):
    chunks = []
    idx = 0
    while idx < len(line):
        chunks.append(line[idx:idx+target_len])
        idx += target_len
    return chunks


def solve_repeatable(line, target_len):
    return all_instructions_match(split_instruction_chunks(line, target_len))


def fewest_instructions(line):
    for n in range(1, len(line)):
        if solve_repeatable(line, n):
            return n
    return len(line)


def part1(lines):
    for line in lines:
        print(f"{line} = {fewest_instructions(line)}")
    return sum(fewest_instructions(line) for line in lines)


def part2(lines):
    line = ''.join(lines)
    return fewest_instructions(line)


def main():
    lines = sys.stdin.read().strip().split("\n")
    #print("Part1: {}".format(part1(lines)))
    print("Part2: {}".format(part2(lines)))


if __name__ == "__main__":
    main()

