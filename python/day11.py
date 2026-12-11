#!/usr/bin/env python3

import sys
from functools import partial


def acc_plus_x(x, acc):
    return acc + x


def x_minus_acc(x, acc):
    return x - acc


def acc_gt_x_cond(func, x, acc):
    return func(acc) if acc > x else acc


def acc_lt_x_cond(func, x, acc):
    return func(acc) if acc < x else acc


def make_instr_func(instr, cond):
    left, op, right = instr

    if op == '+':
        func = partial(acc_plus_x, int(right, 10))
    else:
        func = partial(x_minus_acc, int(left, 10))

    if cond is None:
        return func

    cond_op, val = cond
    cond_func = acc_gt_x_cond if cond_op == '>' else acc_lt_x_cond

    return partial(cond_func, func, val)


def parse_instr(line):
    cond = None
    if 'if' in line:
        line, right = line.split('if')
        *left, right = right.split(' ')
        cond = (left[-1], int(right, 10))

    left, op, right = line.strip()[6:].split(' ')
    instr = (left.strip(), op.strip(), right.strip())
    return make_instr_func(instr, cond)


def parse(lines):
    return [parse_instr(line.strip()) for line in lines]


def run(acc, instrs):
    for instr in instrs:
        acc = instr(acc)
    return acc


def part1(lines):
    instrs = parse(lines)
    return run(2026, instrs)


def part2(lines):
    pass


def main():
    lines = sys.stdin.read().strip().split("\n")
    print("Part1: {}".format(part1(lines)))
    print("Part2: {}".format(part2(lines)))


if __name__ == "__main__":
    main()

