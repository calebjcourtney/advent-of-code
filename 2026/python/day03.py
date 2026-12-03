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
    point_set = {Point(p.x, p.y) for p in points}
    rotated = 0
    for (x1, y1), (x2, y2) in combinations(point_set, 2):
        dx, dy = x2 - x1, y2 - y1
        if dx < 0:
            x1, y1, x2, y2 = x2, y2, x1, y1
            dx, dy = -dx, -dy
        if (
            dx > 0
            and dy > 0
            and Point(x1 - dy, y1 + dx) in point_set
            and Point(x2 - dy, y2 + dx) in point_set
        ):
            rotated += 1

    return rotated


@timeit
def main():
    data = get_data("03")
    grid = parse_grid(data, keep_values = "#")

    p1_result = part_one(grid)
    print(p1_result)

    p2_result = part_two(grid) + p1_result
    print(p2_result)
