from intcode import Intcode
from utils import get_data


def run(program, value):
    machine = Intcode(program, [value])
    machine.run()
    if len(machine.outputs) != 1:
        raise ValueError(f"expected one output, got {list(machine.outputs)}")
    return machine.outputs[-1]


def part_one(program):
    return run(program, 1)


def part_two(program):
    return run(program, 2)


def main():
    program = get_data("09")
    print(part_one(program))
    print(part_two(program))


if __name__ == "__main__":
    main()
