from utils import DIRS
from utils import Point
from utils import get_line_data
from utils import get_nums
from utils import timeit

from collections import deque


def parse(lines):
    graph = {}
    for line in lines:
        if "/dev/grid/" not in line:
            continue
        x, y, size, used, avail, *_ = get_nums(line)
        graph[Point(x, y)] = (size, used, avail)
    return graph


@timeit
def part_one(graph):
    items = list(graph.values())
    viable = 0
    for index, (_, used, _) in enumerate(items):
        if used == 0:
            continue
        for other, (_, _, avail) in enumerate(items):
            if index != other and used <= avail:
                viable += 1
    return viable


@timeit
def part_two(graph):
    size = {point: values[0] for point, values in graph.items()}
    used = {point: values[1] for point, values in graph.items()}
    empty = next(point for point, amount in used.items() if amount == 0)
    goal = max((point for point in graph if point.y == 0), key=lambda point: point.x)

    walls = {point for point, amount in used.items() if amount > size[empty]}
    movable = [point for point in graph if point not in walls]

    queue = deque([(empty, goal, 0)])
    seen = {(empty, goal)}
    while queue:
        empty_pos, goal_pos, steps = queue.popleft()
        if goal_pos == Point(0, 0):
            return steps

        for direction in DIRS:
            nxt = empty_pos + direction
            if nxt not in graph or nxt in walls:
                continue

            new_goal = empty_pos if nxt == goal_pos else goal_pos
            state = (nxt, new_goal)
            if state not in seen:
                seen.add(state)
                queue.append((nxt, new_goal, steps + 1))

    raise ValueError("no path for the goal data")


@timeit
def main():
    data = get_line_data("22")
    graph = parse(data)
    print(part_one(graph))
    print(part_two(graph))


if __name__ == '__main__':
    main()
