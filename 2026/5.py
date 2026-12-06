#!/usr/bin/env python3
import re
from collections import deque

def op_num(curr, val):
    return curr * 10 + val

def op_mul(curr, val):
    return curr * val

def op_div(curr, val):
    return curr // val

def op_replace(curr, val1, val2):
    return int(str(curr).replace(str(val1), str(val2)))

def op_oct(curr):
    return int(format(curr, 'o'))

def op_bksp(curr):
    return curr // 10

op_patterns = [
    (r"\[(\d+)\]", op_num),
    (r"\[\*(\d+)\]", op_mul),
    (r"\[\/(\d+)\]", op_div),
    (r"\[(\d+)->(\d+)\]", op_replace),
    (r"\[oct\]", op_oct),
    (r"\[bksp\]", op_bksp)
]

def parse_ops(buttons):
    operations = []

    for button in buttons:
        for pattern, func in op_patterns:
            for match in re.finditer(pattern, button):
                args = tuple(map(int, match.groups()))
                operations.append((func, args))
    
    return operations

def find_numbers(operations, max_depth = None, max_value = None):
    queue = deque([(0, 0)]) # (value, depth)
    numbers = {0}

    while queue:
        value, depth = queue.popleft()

        if max_depth is not None and depth >= max_depth:
            continue

        for func, args in operations:
            new_value = func(value, *args)

            if new_value in numbers:
                continue

            if max_value is not None and new_value > max_value:
                continue

            numbers.add(new_value)
            queue.append((new_value, depth + 1))
    
    return numbers

with open("5.input") as file:
    buttons = file.readline().strip().split()
    operations = parse_ops(buttons)
    
    # Part One
    print(sum(find_numbers(operations, 3)))

    # Part Two
    print(sum(find_numbers(operations, None, 9999)))


