#!/usr/bin/env python3

import sys
from collections import defaultdict


def parse(lines):
    h = len(lines)
    w = len(lines[0])
    grid = []
    for line in lines:
        grid.append(list(line.strip()))
    return grid


def enumerate_grid(grid):
    for y, row in enumerate(grid):
        for x, c in enumerate(row):
            yield (x, y), c


def enumerate_neighbours(pos, grid):
    h = len(grid)
    w = len(grid[0])
    px, py = pos
    for dx, dy in [(0,-1), (1, 0), (0, 1), (-1, 0)]:
        x = px + dx
        y = py + dy
        if x < 0 or x >= w or y < 0 or y >= h:
            continue
        yield (x, y), grid[y][x]


def connections(pos, grid):
    conns = defaultdict(lambda: 'X')
    x, y = pos

    for (px, py), c in enumerate_neighbours(pos, grid):
        dx, dy = px - x, py - y
        dpos = (dx, dy)

        if dx == 0:
            if dy == -1 and c in '.|F7':
                conns['top'] = c
            elif dy == 1 and c in '.|LJ':
                conns['bottom'] = c
        elif dy == 0:
            if dx == -1 and c in '.-FL':
                conns['left'] = c
            elif dx == 1 and c in '.-7J':
                conns['right'] = c
    return conns


def has_potential_connections(pos, grid):
    conns = [c for _, c in connections(pos, grid).items()]

    #if pos == (2,7):
    #    print('conns', grid[pos[0]][pos[1]], list(connections(pos, grid).items()))

    if len(conns) == 2:
        return True

    pipe_count = len([c for c in conns if c in 'F7LJ|-'])
    if pipe_count == 2:
        return True

    dmg_count = len([c for c in conns if c in '.'])
    if pipe_count == 1 and dmg_count == 1:
        return True


def deduce(grid):
    new_grid = [row.copy() for row in grid]
    while True:
        q = []
        for pos, c in enumerate_grid(new_grid):
            if c == '.' and has_potential_connections(pos, new_grid):
                q.append(pos)

        if not q:
            break

        visited = set()
        while q:
            pos = q.pop(0)
            x, y = pos
            visited.add(pos)
            conns = connections(pos, new_grid)
            found = False

            if len(conns) == 2:
                if 'top' in conns and 'bottom' in conns:
                    new_grid[y][x] = '|'
                elif 'top' in conns and 'left' in conns:
                    new_grid[y][x] = 'J'
                elif 'top' in conns and 'right' in conns:
                    new_grid[y][x] = 'L'
                elif 'bottom' in conns and 'left' in conns:
                    new_grid[y][x] = '7'
                elif 'bottom' in conns and 'right' in conns:
                    new_grid[y][x] = 'F'
                elif 'left' in conns and 'right' in conns:
                    new_grid[y][x] = '-'
            else:
                if conns['left'] in '-FL':
                    if conns['right'] in '-J7':
                        new_grid[y][x] = '-'
                    elif conns['top'] in '|F7':
                        new_grid[y][x] = 'J'
                    elif conns['bottom'] in '|JL':
                        new_grid[y][x] = '7'
                    elif conns['right'] == '.' and conns['top'] != '.' and conns['bottom'] != '.':
                        new_grid[y][x] = '-'
                    elif conns['top'] == '.' and conns['right'] != '.' and conns['bottom'] != '.':
                        new_grid[y][x] = 'J'
                    elif conns['bottom'] == '.' and conns['top'] != '.' and conns['right'] != '.':
                        new_grid[y][x] = '7'
                elif conns['right'] in '-J7':
                    if conns['top'] in '|F7':
                        new_grid[y][x] = 'L'
                    elif conns['bottom'] in '|JL':
                        new_grid[y][x] = 'F'
                    elif conns['left'] == '.' and conns['top'] != '.' and conns['bottom'] != '.':
                        new_grid[y][x] = '-'
                    elif conns['top'] == '.' and conns['right'] != '.' and conns['bottom'] != '.':
                        new_grid[y][x] = 'L'
                    elif conns['bottom'] == '.' and conns['top'] != '.' and conns['right'] != '.':
                        new_grid[y][x] = 'F'
                elif conns['top'] in '|F7':
                    if conns['bottom'] in '|JL':
                        new_grid[y][x] = '|'
                    elif conns['left'] == '.' and conns['top'] != '.' and conns['bottom'] != '.':
                        new_grid[y][x] = 'J'
                    elif conns['right'] == '.' and conns['right'] != '.' and conns['bottom'] != '.':
                        new_grid[y][x] = 'L'
                    elif conns['bottom'] == '.' and conns['top'] != '.' and conns['right'] != '.':
                        new_grid[y][x] = '|'
                elif conns['bottom'] in '|JL':
                    if conns['left'] == '.' and conns['top'] != '.' and conns['bottom'] != '.':
                        new_grid[y][x] = '7'
                    elif conns['right'] == '.' and conns['right'] != '.' and conns['bottom'] != '.':
                        new_grid[y][x] = 'F'
                    elif conns['top'] == '.' and conns['top'] != '.' and conns['right'] != '.':
                        new_grid[y][x] = '|'

            if found:
                for npos, _ in enumerate_neighbours(pos, new_grid):
                    if npos not in visited:
                        q.append(npos)
    return new_grid


def print_grid(grid):
    h = len(grid)
    w = len(grid[0])
    print('┏' + ('━' * w) + '┓')
    for row in grid:
        print('┃' + ''.join(row) + '┃')
    print('┗' + ('━' * w) + '┛')


def score_grid(grid):
    score_map = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13, '.': 0, '#': 0}
    score = 0
    for (x, y), c in enumerate_grid(grid):
        val = score_map[c]
        score += val * (1 + y + (x * 1000))
    return score


def part1(lines):
    grid = parse(lines)
    new_grid = deduce(grid)
    #print_grid(new_grid)
    return score_grid(new_grid)

def part2(lines):
    pass


def main():
    lines = sys.stdin.read().strip().split("\n")
    print("Part1: {}".format(part1(lines)))
    print("Part2: {}".format(part2(lines)))


if __name__ == "__main__":
    main()

