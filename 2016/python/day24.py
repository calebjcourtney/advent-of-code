from utils import get_distances
from utils import get_line_data
from utils import parse_grid
from utils import timeit

from itertools import permutations


def parse(lines):
    grid = parse_grid(lines)
    loc = {int(value): point for point, value in grid.items() if value.isdigit()}
    open_cells = {point: value for point, value in grid.items() if value != "#"}

    dist = {}
    for src_name, src in loc.items():
        reached = get_distances(open_cells, src)
        for dst_name, dst in loc.items():
            dist[src_name, dst_name] = reached[dst]

    return loc, dist


def shortest(loc, dist, return_home):
    others = [number for number in loc if number != 0]
    best = None
    for perm in permutations(others):
        path = (0, *perm, 0) if return_home else (0, *perm)
        length = sum(dist[start, end] for start, end in zip(path, path[1:]))
        if best is None or length < best:
            best = length

    return best


@timeit
def part_one(loc, dist):
    return shortest(loc, dist, return_home=False)


@timeit
def part_two(loc, dist):
    return shortest(loc, dist, return_home=True)


@timeit
def main():
    data = get_line_data("24")
    loc, dist = parse(data)
    print(part_one(loc, dist))
    print(part_two(loc, dist))


if __name__ == '__main__':
    main()
