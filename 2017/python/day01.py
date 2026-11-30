from utils import get_data
from utils import timeit
from utils import Point

@timeit
def solve(data: str, rotation: int):
    rotated = data[rotation:] + data[:rotation]
    return sum(a for a, b in zip(data, rotated) if a == b)


@timeit
def main():
    data = list(map(int, get_data("01")))

    p1_result = solve(data, 1)
    print(p1_result)

    p2_result = solve(data, len(data) // 2)
    print(p2_result)
