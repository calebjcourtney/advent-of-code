from utils import get_data
from utils import timeit


@timeit
def solve(data):
    score = 0
    depth = 0
    garbage = 0
    in_garbage = False
    cancel_next = False

    for char in data:
        if cancel_next:
            cancel_next = False
            continue

        if in_garbage:
            if char == "!":
                cancel_next = True
            elif char == ">":
                in_garbage = False
            else:
                garbage += 1
        elif char == "<":
            in_garbage = True
        elif char == "{":
            depth += 1
            score += depth
        elif char == "}":
            depth -= 1

    return score, garbage


@timeit
def main():
    data = get_data("09")

    p1_result, p2_result = solve(data)
    print(p1_result)
    print(p2_result)
