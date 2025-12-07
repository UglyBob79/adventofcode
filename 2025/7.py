#!/usr/bin/env python3

with open("7.input") as file:
    grid = [list(line.strip()) for line in file.readlines()]

    beams = [0] * len(grid[0])
    beams[grid[0].index('S')] = 1
    splits = 0

    for y in range(len(grid)):
        for x in range(len(beams)):
            if beams[x] > 0 and grid[y][x] == '^':
                beams[x - 1] = beams[x - 1] + beams[x]
                beams[x + 1] = beams[x + 1] + beams[x]
                beams[x] = 0
                splits += 1

    print(splits)
    print(sum(beams))

