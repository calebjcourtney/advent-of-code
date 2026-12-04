from utils import get_line_data
from utils import timeit
from utils import get_nums

from collections import defaultdict


def find_group(data, seed):
    changed = True
    group = {seed}
    while changed:
        changed = False
        for line in data:
            source, *rest = get_nums(line)
            rest = set(rest)
            if source in group and not (len(rest) == len(rest & group)):
                group |= rest
                changed = True

    return group


@timeit
def part_one(data):
    return len(find_group(data, 0))


def already_found(groups, source):
    for group in groups:
        if source in group:
            return True


@timeit
def part_two(data):
    sources = set()
    for line in data:
        source, *rest = get_nums(line)
        sources.add(source)

    groups = []
    for source in sources:
        if already_found(groups, source):
            continue

        group = find_group(data, source)
        if group not in groups:
            groups.append(group)

    return len(groups)


@timeit
def main():
    data = get_line_data("12")

    p1_result = part_one(data)
    print(p1_result)

    p2_result = part_two(data)
    print(p2_result)

