from utils import get_data
from utils import get_line_data
from utils import get_int_data
from utils import parse_grid
from utils import timeit
from utils import Point

from collections import deque


@timeit
def part_one(data):
    skip = 0
    rotations = 0
    nums = list(range(256))
    for l in data:
        nums[:l + 1] = nums[:l + 1][::-1]

        rot = l + skip
        nums = deque(nums)
        nums.rotate(-rot)
        nums = list(nums)

        rotations += rot
        skip += 1

    nums = deque(nums)
    nums.rotate(rotations)
    return nums[0] * nums[1]


@timeit
def part_two(data):
    for line in data:
        pass


@timeit
def main():
    lengths = list(map(int, get_data("10").split(',')))

    p1_result = part_one(lengths)
    print(p1_result)

    p2_result = part_two(lengths)
    print(p2_result)

