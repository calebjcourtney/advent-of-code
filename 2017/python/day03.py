from utils import E
from utils import Point
from utils import get_int_data
from utils import manhattan
from utils import timeit


def build_grid(num, stress=False):
    grid = {Point(0, 0): 1}
    if not stress and num == 1:
        return grid

    pos = Point(0, 0)
    direction = E
    value = 1

    while True:
        pos += direction
        if stress:
            value = sum(grid.get(neighbor, 0) for neighbor in pos.neighbors_8)
        else:
            value += 1
        grid[pos] = value

        if (stress and value > num) or (not stress and value == num):
            return grid

        left = Point(-direction.y, direction.x)
        if pos + left not in grid:
            direction = left


@timeit
def part_one(num):
    grid = build_grid(num)
    point = next(point for point, value in grid.items() if value == num)
    return manhattan(point, Point(0, 0))


@timeit
def part_two(num):
    grid = build_grid(num, stress=True)
    return max(grid.values())


@timeit
def main():
    data = get_int_data("03")[0]

    p1_result = part_one(data)
    print(p1_result)

    p2_result = part_two(data)
    print(p2_result)
