from utils import get_int_data
from utils import timeit
from utils import mult

from collections import Counter

@timeit
def main():
    data = get_int_data("01")
    data = Counter(data).most_common()

    # part 1
    print(mult(x[0] for x in data[:3]))
    # part 2
    print(mult(x[0] for x in data[-3:]))
