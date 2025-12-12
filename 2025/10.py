#!/usr/bin/env python3

from collections import deque

def click_light(lights, button):
    return "".join(
        ('#' if l == '.' else '.') if i in button else l
        for i, l in enumerate(lights)
    )

def click_bfs(machine):
    print(machine)

    max_depth = 100

    goal = machine['lights']
    start = "." * len(goal)
    visited = {start}

    queue = deque([(start, [])])   # (state, seq)

    while queue:
        lights, seq = queue.popleft()

        # Goal reached?
        if lights == goal:
            return seq

        if len(seq) == max_depth:
            continue

        for button in machine['buttons']:
            new_lights = click_light(lights, button)

            #print(lights, button, "=>", new_lights)
            if new_lights not in visited:
                visited.add(new_lights)
                queue.append((new_lights, seq + [button]))

    return None

with open("10.input") as file:

    machines = [
        {
            'lights': next(p[1:-1] for p in parts if p.startswith('[')),
            'buttons': [
                set(map(int, p[1:-1].split(',')))
                for p in parts if p.startswith('(')
            ],
            'joltage': [list(map(int, p[1:-1].split(','))) for p in parts if p[0] == '{'][0]
        }
        for line in file
        for parts in [line.strip().split()]
    ]

    print(sum([len(click_bfs(machine)) for machine in machines]))

    # TODO Solve a stupid equation system for part 2
