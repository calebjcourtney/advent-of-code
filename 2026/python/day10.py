from heapq import heappop, heappush
from math import prod

from utils import DIRS
from utils import get_data
from utils import get_distances
from utils import parse_grid
from utils import timeit


@timeit
def part_one(grids):
    output = 1
    for grid in grids:
        tmp = 0
        grid = {key: value for key, value in grid.items() if value != "#"}
        starting_points = {key for key, value in grid.items() if value == "@"}
        end_points = {key for key, value in grid.items() if value == "S"}

        for s in starting_points:
            dist = get_distances(grid, s)
            tmp += sum([dist.get(e, 0) for e in end_points])

        output *= tmp

    return output


def broadcast(grid):
    open_cells = {point: value for point, value in grid.items() if value != "#"}
    robots = tuple(point for point, value in open_cells.items() if value == "@")
    distances = {}
    for shelter in (point for point, value in open_cells.items() if value == "S"):
        distances.update(get_distances(open_cells, shelter))

    def remaining(positions):
        return max(distances[point] for point in positions)

    start = robots
    queue = [(remaining(start), 0, start)]
    best = {start: 0}
    while queue:
        estimate, steps, positions = heappop(queue)
        if steps != best[positions]:
            continue
        if estimate == steps:
            return steps

        steps += 1
        for direction in DIRS:
            nxt = tuple(
                point + direction if point + direction in open_cells else point
                for point in positions
            )
            if steps < best.get(nxt, steps + 1):
                best[nxt] = steps
                heappush(queue, (steps + remaining(nxt), steps, nxt))


@timeit
def part_two(grids):
    return prod(broadcast(grid) for grid in grids)


@timeit
def main():
    data = get_data("10")
    sections = data.split("\n\n")
    grids = list(map(parse_grid, sections))

    p1_result = part_one(grids)
    print(p1_result)

    p2_result = part_two(grids)
    print(p2_result)
