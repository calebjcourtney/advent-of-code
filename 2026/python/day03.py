from utils import get_data
from utils import parse_grid
from utils import timeit
from utils import Point

from collections import defaultdict
from itertools import combinations


@timeit
def part_one(points):
    by_row = defaultdict(set)
    for point in points:
        by_row[point.y].add(point.x)

    total = 0
    for y, xs in by_row.items():
        for x1, x2 in combinations(sorted(xs), 2):
            d = x2 - x1
            below = by_row.get(y + d)
            if below is not None and x1 in below and x2 in below:
                total += 1

    return total


@timeit
def part_two(points):
    point_set = set(points)
    total = 0
    for a, b in combinations(point_set, 2):
        dx = b.x - a.x
        dy = b.y - a.y
        for rx, ry in ((-dy, dx), (dy, -dx)):
            c = Point(a.x + rx, a.y + ry)
            d = Point(b.x + rx, b.y + ry)
            total += c in point_set and d in point_set

    return total // 4


@timeit
def main():
    data = get_data("03")
    grid = parse_grid(data, keep_values = "#")
    data = grid.keys()

    p1_result = part_one(grid)
    print(p1_result)

    p2_result = part_two(data)
    print(p2_result)
