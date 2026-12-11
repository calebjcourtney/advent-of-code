from utils import get_line_data
from utils import timeit

LOW = -10**30
HIGH = 10**30
TARGET = 2026


def parse(line):
    tokens = line.split()
    sign, offset = (1, int(tokens[4])) if tokens[2] == "acc" else (-1, int(tokens[2]))

    if len(tokens) == 5:
        return sign, offset, LOW, HIGH

    threshold = int(tokens[8])
    if tokens[7] == "<":
        return sign, offset, LOW, threshold

    return sign, offset, threshold, HIGH


def apply(acc, sign, offset, low, high):
    if low < acc < high:
        return offset + sign * acc
    return acc


def merge(intervals):
    merged = []
    for left, right in sorted(intervals):
        if left >= right:
            continue

        if merged and left < merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], right))
        else:
            merged.append((left, right))

    return merged


def predecessors(intervals, sign, offset, low, high):
    found = []
    for left, right in intervals:
        found.append((left, min(right, low + 1)))
        found.append((max(left, high - 1), right))

        if sign == 1:
            found.append((max(left - offset, low), min(right - offset, high)))
        else:
            found.append((max(offset - right, low), min(offset - left, high)))

    return merge(found)


@timeit
def part_one(program):
    acc = TARGET
    for instruction in program:
        acc = apply(acc, *instruction)

    return acc


@timeit
def part_two(program):
    intervals = [(TARGET - 1, TARGET + 1)]
    for instruction in reversed(program):
        intervals = predecessors(intervals, *instruction)

    return sum(right - left - 1 for left, right in intervals)


@timeit
def main():
    program = list(map(parse, get_line_data("11")))

    p1_result = part_one(program)
    print(p1_result)

    p2_result = part_two(program)
    print(p2_result)


if __name__ == "__main__":
    main()
