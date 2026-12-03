#!/usr/bin/env python3

from itertools import permutations

def calc_dist_map(waypoints):
    dist_map = dict()

    for a in waypoints:
        for b in waypoints:
            a_pos = waypoints.find(a)
            b_pos = waypoints.find(b)
            dist = (b_pos - a_pos + len(waypoints)) % len(waypoints)
            if dist == 0:
                dist = 6

            dist_map[(a, b)] = dist

            #print(a, b, ": ", a_pos, b_pos, dist)

    return dist_map

def dist_prio(waypoints, dist_map):
    best_order = max(
        permutations(waypoints),
        key=lambda p: sum(
            dist_map[(a, b)]
            for a, b in zip(p, p[1:])
        )
    )

    return {char: i for i, char in enumerate(best_order)}

with open("2.input") as file:
    waypoints = "roygbv"
    dist_map = calc_dist_map(waypoints)

    # Always start on 'r'
    program = 'r' + file.readlines()[0].strip()

    # Part One
    moves = [(a, b) for a, b in zip(program, program[1:])]
    dist = sum([dist_map[move] for move in moves])
    print(dist)

    # Part Two
    # Which order cost the most?
    priority = dist_prio(waypoints, dist_map)
    sorted_program = ''.join(sorted(program, key=priority.get))

    moves = [(a, b) for a, b in zip(sorted_program, sorted_program[1:])]
    dist = sum([dist_map[move] for move in moves])
    print(dist)

