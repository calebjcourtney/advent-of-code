from utils import get_data
from utils import timeit

DIRS = {
    "n":  ( 0,  1, -1),
    "s":  ( 0, -1,  1),
    "ne": ( 1,  0, -1),
    "sw": (-1,  0,  1),
    "se": ( 1, -1,  0),
    "nw": (-1,  1,  0),
}


def walk(instructions):
    x = y = z = 0
    furthest = 0
    for step in instructions:
        dx, dy, dz = DIRS[step]
        x += dx
        y += dy
        z += dz
        furthest = max(furthest, max(abs(x), abs(y), abs(z)))

    return max(abs(x), abs(y), abs(z)), furthest


@timeit
def main():
    data = get_data("11").split(",")

    p1_result, p2_result = walk(data)
    print(p1_result)
    print(p2_result)
