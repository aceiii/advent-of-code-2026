#!/usr/bin/env python3

import sys
from itertools import chain, product, combinations_with_replacement


def make_button(op, arg):
    if op == 'oct':
        def oct_button(current):
            n = int(f"{current:o}", 10)
            #print(f"oct: {current}, {n}")
            return n
        return oct_button
    elif op == 'bksp':
        def bksp_button(current):
            return current // 10
        return bksp_button
    elif op == 'mult':
        def mult_button(current):
            return current * arg
        return mult_button
    elif op == 'div':
        def div_button(current):
            return current // arg
        return div_button
    elif op == 'rep':
        def rep_button(current):
            return int(f"{current}".replace(str(arg[0]), str(arg[1])), 10)
        return rep_button
    elif op == 'app':
        def app_button(current):
            return (current * 10) + arg
        return app_button


def parse_buttons(line):
    buttons = []
    for part in line.strip().split(' '):
        b = part.strip('[]')
        if b == 'oct':
            buttons.append((part, make_button('oct', None)))
        elif b == 'bksp':
            buttons.append((part, make_button('bksp', None)))
        elif b[0] == '*':
            buttons.append((part, make_button('mult', int(b[1:], 10))))
        elif b[0] == '/':
            buttons.append((part, make_button('div', int(b[1:], 10))))
        else:
            b2 = list(b.split('->'))
            if len(b2) == 2:
                buttons.append((part, make_button('rep', (int(b2[0],10), int(b2[1],10)))))
            else:
                buttons.append((part, make_button('app', int(b2[0],10))))
    return buttons


def press_buttons(ops):
    num = 0
    for op in ops:
        num = op(num)
    return num


def part1(lines):
    buttons = parse_buttons(lines[0])
    nums = set()
    for r in range(1, 4):
        for ops_names in product(buttons, repeat= r):
            names, ops = zip(*ops_names)
            nums.add(press_buttons(ops))
    return sum(nums)


def part2(lines):
    buttons = parse_buttons(lines[0])
    nums = set()
    queue = [0]
    while queue:
        n = queue.pop()
        nums.add(n)

        for name, op in buttons:
            nn = op(n)
            if nn < 10000 and nn not in nums:
                queue.append(nn)
    return sum(nums)


def main():
    lines = sys.stdin.read().strip().split("\n")
    print("Part1: {}".format(part1(lines)))
    print("Part2: {}".format(part2(lines)))


if __name__ == "__main__":
    main()

