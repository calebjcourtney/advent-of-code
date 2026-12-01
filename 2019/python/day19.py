from functools import lru_cache

from intcode import Intcode
from utils import get_data


def beam_at(program):
    @lru_cache(maxsize=None)
    def beam(x, y):
        if x < 0 or y < 0:
            return 0
        machine = Intcode(program, [x, y])
        return machine.run_to_output()

    return beam


def part_one(program):
    beam = beam_at(program)
    return sum(beam(x, y) == 1 for y in range(50) for x in range(50))


def part_two(program):
    beam = beam_at(program)
    y = 100
    x = 0
    while y <= 20000:
        while beam(x, y) != 1:
            x += 1
            if x > y * 2:
                break
        if beam(x, y) == 1 and y >= 99 and beam(x + 99, y - 99) == 1:
            return x * 10000 + (y - 99)
        y += 1
    raise RuntimeError("tractor beam never fit a 100x100 square")


def main():
    program = get_data("19")
    print(part_one(program))
    print(part_two(program))


if __name__ == "__main__":
    main()
