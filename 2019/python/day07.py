from itertools import permutations

from intcode import Intcode
from utils import get_data


def thrust(program, phases, feedback):
    machines = [Intcode(program, [phase]) for phase in phases]
    signal = 0
    last = 0
    while True:
        for index, machine in enumerate(machines):
            machine.add_input(signal)
            output = machine.run_to_output()
            if output is None:
                return last
            signal = output
            if index == len(machines) - 1:
                last = signal
        if not feedback:
            return last


def best(program, phases, feedback):
    return max(thrust(program, perm, feedback) for perm in permutations(phases))


def part_one(program):
    return best(program, range(5), False)


def part_two(program):
    return best(program, range(5, 10), True)


def main():
    program = get_data("07")
    print(part_one(program))
    print(part_two(program))


if __name__ == "__main__":
    main()
