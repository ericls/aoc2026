from collections import Counter

from more_itertools import pairwise

start = "r"
pattern = "roygbv"
length = len(pattern)
indexes = {k: i for i, k in enumerate(pattern)}


def get_distance(a, b):
    ia = indexes[a]
    ib = indexes[b]
    d = ib - ia
    if d <= 0:
        d += length
    return d


def get_distance_of_inst(inst):
    return sum(get_distance(*pair) for pair in pairwise(start + inst))


def reorg(inst):
    cur = start
    counter = Counter(inst)
    res = 0
    while counter:
        if cur in counter:
            c = counter.pop(cur)
            res += length * c
        else:
            furthest = max(counter.keys(), key=lambda k: get_distance(cur, k))
            res += get_distance(cur, furthest)
            counter[furthest] -= 1
            cur = furthest
    return res
