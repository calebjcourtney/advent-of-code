from utils import get_data
from utils import timeit


@timeit
def solve(data):
    seen = {' '.join(map(str, data)): 0}
    steps = 0
    hash = None

    index = data.index(max(data))
    while True:
        num = data[index]
        data[index] = 0
        for x in range(1, num + 1):
            data[(index + x) % len(data)] += 1

        steps += 1
        hash = ' '.join(map(str, data))
        if hash in seen:
            break

        seen[hash] = steps
        index = data.index(max(data))

    return steps, (steps - seen[hash])


@timeit
def main():
    data = get_data("06")
    data = list(map(int, data.split()))

    p1_result, p2_result = solve(data)
    print(p1_result)
    print(p2_result)

