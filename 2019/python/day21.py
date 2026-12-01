from intcode import Intcode
from utils import get_data

WALK = """\
OR A J
AND B J
AND C J
NOT J J
AND D J
WALK
"""

RUN = """\
OR A J
AND B J
AND C J
NOT J J
AND D J
NOT E T
NOT T T
OR H T
AND T J
RUN
"""


def spring(program, script):
    machine = Intcode(program)
    for char in script:
        machine.add_input(ord(char))
    machine.run()
    numbers = [value for value in machine.outputs if value > 127]
    if not numbers:
        message = "".join(chr(value) for value in machine.outputs)
        raise RuntimeError(message)
    return numbers[-1]


def part_one(program):
    return spring(program, WALK)


def part_two(program):
    return spring(program, RUN)


def main():
    program = get_data("21")
    print(part_one(program))
    print(part_two(program))


if __name__ == "__main__":
    main()
