from collections import defaultdict

from intcode import Intcode
from utils import get_data

DIRECTIONS = [(0, -1), (1, 0), (0, 1), (-1, 0)]


def paint(program, start):
    machine = Intcode(program)
    panels = defaultdict(int)
    position = (0, 0)
    panels[position] = start
    facing = 0
    painted = set()

    while not machine.halted:
        machine.add_input(panels[position])
        color = machine.run_to_output()
        turn = machine.run_to_output()
        if color is None or turn is None:
            break
        panels[position] = color
        painted.add(position)
        facing = (facing + (1 if turn == 1 else -1)) % 4
        dx, dy = DIRECTIONS[facing]
        position = (position[0] + dx, position[1] + dy)

    return panels, painted


def render(panels):
    whites = [point for point, color in panels.items() if color == 1]
    min_x = min(x for x, _ in whites)
    max_x = max(x for x, _ in whites)
    min_y = min(y for _, y in whites)
    max_y = max(y for _, y in whites)
    rows = []
    for y in range(min_y, max_y + 1):
        rows.append("".join("#" if panels[(x, y)] == 1 else " " for x in range(min_x, max_x + 1)))
    return "\n".join(rows)


def part_one(program):
    _, painted = paint(program, 0)
    return len(painted)


def part_two(program):
    panels, _ = paint(program, 1)
    return render(panels)


def main():
    program = get_data("11")
    print(part_one(program))
    print(part_two(program))


if __name__ == "__main__":
    main()
