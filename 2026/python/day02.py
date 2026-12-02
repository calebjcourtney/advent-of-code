from utils import get_data
from utils import timeit

from collections import Counter

PATTERN = 'roygbv'

@timeit
def solve(data):
    index = 0
    distance = 0
    for i in data:
        next_index = PATTERN.index(i)
        distance += (next_index - index) if next_index > index else (next_index - index + len(PATTERN))
        index = next_index

    return distance

@timeit
def main():
    data = get_data("02")

    p1_result = solve(data)
    print(p1_result)

    p2_data = ''.join(letter * Counter(data)[letter] for letter in 'rvbgyo')
    p2_result = solve(p2_data)
    print(p2_result)
