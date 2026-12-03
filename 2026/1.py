#!/usr/bin/env python3
from collections import Counter
from functools import reduce

with open("1.input") as file:
    counter = Counter()
    for item in file:
        counter[int(item.strip())] += 1

    print(reduce(lambda x, y: x * y, [key for key, count in counter.most_common(3)], 1))
    print(reduce(lambda x, y: x * y, [key for key, count in counter.most_common()[:-4:-1]], 1))
