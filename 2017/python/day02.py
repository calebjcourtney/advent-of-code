from utils import get_line_data
from utils import get_nums
from utils import timeit
from utils import Point

from itertools import permutations


@timeit
def part_one(data):
    total = 0
    for line in data:
        total += max(line) - min(line)

    return total


@timeit
def part_two(data):
    total = 0
    for line in data:
        for a, b in permutations(line, 2):
            if a == (a // b) * b:
                total += a // b

    return total


@timeit
def main():
    data = list(map(get_nums, get_line_data("02")))

    p1_result = part_one(data)
    print(p1_result)

    p2_result = part_two(data)
    print(p2_result)
