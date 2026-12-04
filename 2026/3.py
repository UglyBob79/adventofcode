#!/usr/bin/env python3

def in_bounds(grid, x, y):
    return 0 <= y < len(grid) and 0 <= x < len(grid[x])

with open("3.input") as file:
    grid = [list(line.strip()) for line in file.readlines()]

    count = 0
    for y1 in range(len(grid) - 1):
        for x1 in range(len(grid[y1]) - 1):
            if grid[y1][x1] == '#':
                for x2 in range(x1 + 1, len(grid[y1])):
                    if grid[y1][x2] == '#':
                        dx = x2 - x1
                        y2 = y1 + dx
                        
                        if not in_bounds(grid, x2, y2):
                            continue

                        if grid[y2][x2] == '#' and grid[y2][x1] == '#':
                            count += 1
    
    print(count)

    count = 0
    for y1 in range(len(grid) - 1):
        for x1 in range(len(grid[y1]) - 1):
            if grid[y1][x1] == '#':
                for y2 in range(y1, len(grid) - 1):
                    for x2 in range(x1 + 1, len(grid[y1])):
                        if grid[y2][x2] == '#':
                            dx = x2 - x1
                            dy = y2 - y1
                            x3 = x2 - dy
                            y3 = y2 + dx

                            if not in_bounds(grid, x3, y3) or grid[y3][x3] != '#':
                                continue
                            
                            x4 = x1 - dy
                            y4 = y1 + dx

                            if in_bounds(grid, x4, y4) and grid[y4][x4] == '#':
                                count += 1

    print(count)