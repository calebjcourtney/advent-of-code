from utils import get_line_data
from utils import get_nums
from utils import timeit

from itertools import permutations


@timeit
def part_one(data):
    return sum(max(line) - min(line) for line in data)


@timeit
def part_two(data):
    return sum(
        a // b
        for line in data
        for a, b in permutations(line, 2)
        if a == (a // b) * b
    )


@timeit
def main():
    data = list(map(get_nums, get_line_data("02")))

    p1_result = part_one(data)
    print(p1_result)

    p2_result = part_two(data)
    print(p2_result)
