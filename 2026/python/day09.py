import sys

from utils import DIRS
from utils import E
from utils import N
from utils import S
from utils import W
from utils import get_line_data
from utils import parse_grid
from utils import timeit


PIPES = {
    "|": {N, S},
    "-": {E, W},
    "F": {N, E},
    "7": {N, W},
    "L": {S, E},
    "J": {S, W},
}
COST = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def fits(grid, point, shape):
    for direction in DIRS:
        neighbor = point + direction
        connects = direction in PIPES[shape]
        if neighbor not in grid or grid[neighbor] == "#":
            if connects:
                return False
            continue
        if grid[neighbor] == ".":
            continue
        connects_back = -direction in PIPES[grid[neighbor]]
        if connects != connects_back:
            return False
    return True


def candidates(grid, point):
    return [shape for shape in PIPES if fits(grid, point, shape)]


def orientation(grid, point):
    shapes = candidates(grid, point)
    if len(shapes) == 1:
        return shapes[0]
    return None


def print_time(grid):
    total = 0
    for point, tile in grid.items():
        if tile not in COST:
            continue
        total += COST[tile] * (1 + point.y + 1000 * point.x)
    return total


@timeit
def part_one(grid):
    changed = True
    while changed:
        changed = False
        dots = [point for point, tile in grid.items() if tile == "."]
        for point in dots:
            shape = orientation(grid, point)
            if shape is None:
                continue
            grid[point] = shape
            changed = True

    return print_time(grid)


def links(grid, point):
    found = []
    for direction in PIPES[grid[point]]:
        neighbor = point + direction
        tile = grid.get(neighbor)
        if tile in (None, ".", "#"):
            continue
        if -direction in PIPES[tile]:
            found.append(neighbor)
    return found


def cycle_length(grid, start, limit):
    neighbors = links(grid, start)
    if len(neighbors) != 2:
        return None

    prev, curr = start, neighbors[0]
    steps = 1
    while curr != start:
        if limit is not None and steps >= limit:
            return None
        nxts = [nxt for nxt in links(grid, curr) if nxt != prev]
        if len(nxts) != 1:
            return None
        prev, curr = curr, nxts[0]
        steps += 1
    return steps


def repair(grid, dots, index, limit, total):
    if index == len(dots):
        start = next(point for point, tile in grid.items() if tile != "#")
        if cycle_length(grid, start, None) == total:
            return print_time(grid)
        return None

    point = dots[index]
    for shape in candidates(grid, point):
        grid[point] = shape
        if cycle_length(grid, point, limit) is None:
            answer = repair(grid, dots, index + 1, limit, total)
            if answer is not None:
                return answer
        grid[point] = "."
    return None


@timeit
def part_two(grid):
    sys.setrecursionlimit(10000)
    dots = [point for point, tile in grid.items() if tile == "."]
    total = sum(tile != "#" for tile in grid.values())
    limit = 2 * (max(point.y for point in grid) + 1)
    return repair(grid, dots, 0, limit, total)


@timeit
def main():
    data = get_line_data("09")
    grid = parse_grid(data)
    print(part_one(grid))

    print(part_two(grid))


if __name__ == "__main__":
    main()
