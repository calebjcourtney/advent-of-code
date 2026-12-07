from utils import get_data
from utils import timeit


def apply_button(value, button):
    label = button[1:-1]

    if label == "oct":
        return int(oct(value)[2:])
    if label == "bksp":
        return value // 10
    if label.startswith("*"):
        return value * int(label[1:])
    if label.startswith("/"):
        return value // int(label[1:])
    if "->" in label:
        old, new = label.split("->")
        return int(str(value).replace(old, new))
    if value == 0:
        return int(label)

    return int(f"{value}{label}")


def reachable(buttons, max_presses=None, limit=None):
    seen = {0}
    frontier = {0}
    presses = 0

    while frontier and (max_presses is None or presses < max_presses):
        nxt = set()
        for value in frontier:
            for button in buttons:
                result = apply_button(value, button)
                if limit is not None and result > limit:
                    continue
                if result not in seen:
                    seen.add(result)
                    nxt.add(result)
        frontier = nxt
        presses += 1

    return seen


@timeit
def part_one(buttons):
    return sum(reachable(buttons, max_presses=3))


@timeit
def part_two(buttons):
    return sum(reachable(buttons, limit=9999))


@timeit
def main():
    data = get_data("05")
    buttons = data.split()

    p1_result = part_one(buttons)
    print(p1_result)

    p2_result = part_two(buttons)
    print(p2_result)


if __name__ == "__main__":
    main()
