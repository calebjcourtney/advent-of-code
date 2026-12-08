import math

from utils import get_line_data
from utils import timeit

PART_TWO_SHIFT = 100_000_000_000_000


def parse(lines):
    seed = lines[0].split(": ", 1)[1]
    start = int(lines[1].split(": ", 1)[1])
    length = int(lines[2].split(": ", 1)[1])
    return seed, start, length


def step_covering(extra):
    disc = 1 + 8 * extra
    root = math.isqrt(disc)

    if root * root == disc:
        return root // 2

    return (root + 1) // 2


def char_at(seed, index):
    seed_len = len(seed)
    while index >= seed_len:
        n = step_covering(index - seed_len + 1)
        prev_len = seed_len + (n - 1) * n // 2
        offset = index - prev_len
        index = 2 * n - 2 - offset

    return seed[index]


@timeit
def part_one(seed, start, length):
    text = seed
    step = 1
    while len(text) < start + length - 1:
        begin = step - 1
        chunk = text[begin:begin + step]
        text += chunk[::-1]
        step += 1

    return text[start - 1:start + length - 1]


@timeit
def part_two(seed, start, length):
    return "".join(char_at(seed, start + PART_TWO_SHIFT - 1 + index) for index in range(length))


@timeit
def main():
    data = get_line_data("08")
    seed, start, length = parse(data)

    p1_result = part_one(seed, start, length)
    print(p1_result)

    p2_result = part_two(seed, start, length)
    print(p2_result)
