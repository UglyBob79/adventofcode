#!/usr/bin/env python3

from itertools import combinations, product
from math import dist
from functools import reduce
import operator

def calc_dists(circuits):
    return sorted([(dist(c1, c2), (c1, c2)) for c1, c2 in combinations(circuits, 2)])

def merge(circuits, a, b):
    c1 = next((circuit for circuit in circuits if a in circuit), None)
    c2 = next((circuit for circuit in circuits if b in circuit), None)

    if c1 == c2:
        return

    c1.update(c2)
    circuits.remove(c2)

with open("8.input") as file:
    circuits = {
        (int(x), int(y), int(z))
        for line in file.readlines()
        for x, y, z in [line.strip().split(',')]
    }

    dists = calc_dists(circuits)
    out = [{c} for c in circuits]

    part1_end = 9 if file.name == '8.example' else 999 

    for i, (d, (a, b)) in enumerate(dists):
        merge(out, a, b)

        if i == part1_end:
            print(reduce(operator.mul, sorted(len(c) for c in out)[-3:], 1))

        if len(out) == 1:
            print(a[0] * b[0])
            break 
