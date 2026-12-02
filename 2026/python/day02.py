from utils import get_data
from utils import timeit

from collections import Counter

PATTERN = 'roygbv'
P2_ORDER = 'rvbgyo'

@timeit
def solve(data):
    index = 0
    distance = 0
    for i in data:
        next_index = PATTERN.index(i)
        if next_index > index:
            distance += next_index - index
        else:
            distance += next_index - index + len(PATTERN)

        index = next_index

    return distance

@timeit
def main():
    data = get_data("02")

    p1_result = solve(data)
    print(p1_result)

    c = Counter(data)
    p2_data = ""
    for letter in P2_ORDER:
        p2_data += letter * c[letter]

    p2_result = solve(p2_data)
    print(p2_result)
