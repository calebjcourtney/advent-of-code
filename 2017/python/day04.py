from utils import get_line_data
from utils import timeit

from collections import Counter


def valid_line(line):
    return Counter(line).most_common(1)[0][1] == 1

@timeit
def main():
    data = get_line_data("04")

    p1_data = [line.split() for line in data]
    p1_result = sum(map(valid_line, p1_data))
    print(p1_result)

    p2_data = [[''.join(sorted(x)) for x in line] for line in p1_data]
    p2_result = sum(map(valid_line, p2_data))
    print(p2_result)
