from collections import deque

from utils import get_data
from utils import timeit

SUFFIX = [17, 31, 73, 47, 23]


def knot(lengths, rounds=1, size=256):
    skip = 0
    rotations = 0
    nums = list(range(size))

    for _ in range(rounds):
        for length in lengths:
            nums[:length] = nums[:length][::-1]

            rot = length + skip
            nums = deque(nums)
            nums.rotate(-rot)
            nums = list(nums)

            rotations += rot
            skip += 1

    nums = deque(nums)
    nums.rotate(rotations)
    return list(nums)


@timeit
def part_one(lengths):
    nums = knot(lengths)
    return nums[0] * nums[1]


@timeit
def part_two(data):
    lengths = [ord(char) for char in data] + SUFFIX
    sparse = knot(lengths, rounds=64)

    dense = []
    for start in range(0, 256, 16):
        value = 0
        for number in sparse[start:start + 16]:
            value ^= number
        dense.append(value)

    return "".join(f"{value:02x}" for value in dense)


@timeit
def main():
    data = get_data("10")
    lengths = list(map(int, data.split(",")))

    p1_result = part_one(lengths)
    print(p1_result)

    p2_result = part_two(data)
    print(p2_result)
