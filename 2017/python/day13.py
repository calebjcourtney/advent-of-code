from utils import get_line_data
from utils import timeit
from utils import get_nums

import numpy
import itertools
import collections
import re


class Layer:
    def __init__(self, depth, range):
        self.depth = depth
        self.range = range
        self.frequency = (range - 2) * 2 + 2
        self.severity = depth * range

    def caught_at_time(self, time):
        return time % self.frequency == 0

    @property
    def caught(self):
        return self.severity if self.caught_at_time(self.depth) else 0


@timeit
def part_one(data):
    return sum(Layer(depth, scan_range).caught for depth, scan_range in data)


@timeit
def part_two(data):
    for line in data:
        pass


@timeit
def main():
    data = get_line_data("13")
    data = [get_nums(line) for line in data]

    p1_result = part_one(data)
    print(p1_result)

    p2_result = part_two(data)
    print(p2_result)
