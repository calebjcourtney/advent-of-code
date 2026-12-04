from utils import get_line_data
from utils import timeit


def solve(barcode):
    l = len(barcode)

    for seed_length in range(1, l + 1):
        required_colors = {}
        seed_fits = True

        for index, color in enumerate(barcode):
            if color == "?":
                continue

            offset = index % seed_length
            if required_colors.get(offset, color) != color:
                seed_fits = False
                break

            required_colors[offset] = color

        if seed_fits:
            return seed_length

    return l


@timeit
def main():
    data = get_line_data("04")

    p1_result = sum(map(solve, data))
    print(p1_result)

    p2_result = solve("".join(data))
    print(p2_result)
