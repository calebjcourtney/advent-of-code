from collections import deque

from intcode import Intcode
from utils import get_data

DELTA = {1: (0, -1), 2: (0, 1), 3: (-1, 0), 4: (1, 0)}
OPPOSITE = {1: 2, 2: 1, 3: 4, 4: 3}


def explore(program):
    machine = Intcode(program)
    grid = {(0, 0): 1}
    oxygen = None

    def walk(x, y):
        nonlocal oxygen
        for direction, (dx, dy) in DELTA.items():
            nxt = (x + dx, y + dy)
            if nxt in grid:
                continue
            machine.add_input(direction)
            status = machine.run_to_output()
            grid[nxt] = status
            if status == 0:
                continue
            if status == 2:
                oxygen = nxt
            walk(*nxt)
            machine.add_input(OPPOSITE[direction])
            if machine.run_to_output() == 0:
                raise RuntimeError("failed to backtrack")

    walk(0, 0)
    return grid, oxygen


def distances(grid, start):
    queue = deque([(start, 0)])
    seen = {start}
    farthest = 0
    found = {start: 0}
    while queue:
        (x, y), dist = queue.popleft()
        farthest = dist
        found[(x, y)] = dist
        for dx, dy in DELTA.values():
            nxt = (x + dx, y + dy)
            if nxt in seen or grid.get(nxt, 0) == 0:
                continue
            seen.add(nxt)
            queue.append((nxt, dist + 1))
    return found, farthest


def part_one(program):
    grid, oxygen = explore(program)
    found, _ = distances(grid, (0, 0))
    return found[oxygen]


def part_two(program):
    grid, oxygen = explore(program)
    _, farthest = distances(grid, oxygen)
    return farthest


def main():
    program = get_data("15")
    print(part_one(program))
    print(part_two(program))


if __name__ == "__main__":
    main()
