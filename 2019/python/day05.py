from intcode import Intcode
from utils import get_data


def run(program, value):
    vm = Intcode(program, [value])
    vm.run()
    return vm.outputs[-1]


def part_one(program):
    return run(program, 1)


def part_two(program):
    return run(program, 5)


def main():
    program = get_data("05")
    print(part_one(program))
    print(part_two(program))


if __name__ == "__main__":
    main()
