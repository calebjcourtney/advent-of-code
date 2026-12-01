from collections import deque

from intcode import Intcode
from utils import get_data


def network(program):
    computers = []
    for address in range(50):
        machine = Intcode(program, [address])
        machine.run()
        computers.append(machine)

    queues = [deque() for _ in range(50)]
    nat = None
    first_nat_y = None
    previous_nat_y = None

    while True:
        idle = True
        for address, machine in enumerate(computers):
            if queues[address]:
                idle = False
                x, y = queues[address].popleft()
                machine.add_input(x)
                machine.add_input(y)
            else:
                machine.add_input(-1)
            machine.run()
            while len(machine.outputs) >= 3:
                idle = False
                dest = machine.outputs.popleft()
                x = machine.outputs.popleft()
                y = machine.outputs.popleft()
                if dest == 255:
                    if first_nat_y is None:
                        first_nat_y = y
                    nat = (x, y)
                else:
                    queues[dest].append((x, y))
        if idle and nat is not None and all(len(queue) == 0 for queue in queues):
            x, y = nat
            if y == previous_nat_y:
                return first_nat_y, y
            previous_nat_y = y
            queues[0].append((x, y))


def part_one(program):
    return network(program)[0]


def part_two(program):
    return network(program)[1]


def main():
    program = get_data("23")
    first, repeated = network(program)
    print(first)
    print(repeated)


if __name__ == "__main__":
    main()
