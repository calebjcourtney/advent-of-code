from utils import get_int_data
from utils import timeit


@timeit
def solve(data, p2=False):
    steps = 0
    index = 0
    next_index = None

    while 0 <= index < len(data):
        next_index = index + data[index]
        data[index] += -1 if p2 and data[index] >= 3 else 1

        index = next_index
        steps += 1

    return steps


@timeit
def main():
    data = get_int_data("05")
    p1_result = solve(data)
    print(p1_result)

    data = get_int_data("05")
    p2_result = solve(data, True)
    print(p2_result)
