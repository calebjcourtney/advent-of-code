from utils import get_line_data
from utils import timeit
from utils import Point

import networkx as nx

from collections import defaultdict


def build_graph(lines):
    graph = nx.Graph()
    for line in lines:
        light, connections = line.split("-")
        for other in connections.split(","):
            graph.add_edge(int(light), int(other))

    return graph


@timeit
def part_one(lines):
    graph = build_graph(lines)
    middle = nx.center(graph)
    return middle[0]


def wires(lines):
    graph = defaultdict(set)
    for line in lines:
        light, connections = line.split("-")
        light = int(light)
        for other in map(int, connections.split(",")):
            graph[light].add(other)
            graph[other].add(light)
    return graph


def border(graph, start, step):
    path = [start]
    prev, node = start, step
    while True:
        path.append(node)
        if len(graph[node]) == 2:
            return path
        prev, node = node, next(
            nxt for nxt in graph[node]
            if nxt != prev and len(graph[nxt]) <= 3
        )


def build_grid(graph):
    corner = next(node for node, nbrs in graph.items() if len(nbrs) == 2)
    row, col = (border(graph, corner, step) for step in graph[corner])

    grid = {}
    for x, node in enumerate(row):
        grid[Point(x, 0)] = node
    for y, node in enumerate(col):
        grid[Point(0, y)] = node

    for y in range(1, len(row)):
        for x in range(1, len(row)):
            left = grid[Point(x - 1, y)]
            up = grid[Point(x, y - 1)]
            diag = grid[Point(x - 1, y - 1)]
            (grid[Point(x, y)],) = (graph[left] & graph[up]) - {diag}

    return grid


def orientations(point):
    for swap in (False, True):
        x, y = (point.y, point.x) if swap else (point.x, point.y)
        for sign_x in (1, -1):
            for sign_y in (1, -1):
                yield Point(x * sign_x, y * sign_y)


def find_light(grid, anchors, target):
    spots = {node: point for point, node in grid.items()}
    lights = (*anchors, target)
    for placed in zip(*(orientations(spots[light]) for light in lights)):
        placed = dict(zip(lights, placed))
        offset = anchors[lights[0]] - placed[lights[0]]
        if all(placed[light] + offset == point for light, point in anchors.items()):
            return placed[target] + offset


@timeit
def part_two(lines):
    grid = build_grid(wires(lines))
    spot = find_light(
        grid,
        {
            1: Point(47, 30),
            2: Point(29, 59),
            3: Point(56, 35),
        },
        2026,
    )
    return f"{spot.x},{spot.y}"


@timeit
def main():
    data = get_line_data("06")

    p1_result = part_one(data)
    print(p1_result)

    p2_result = part_two(data)
    print(p2_result)


if __name__ == "__main__":
    main()
