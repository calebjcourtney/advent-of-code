import heapq
from collections import deque

from utils import get_line_data

STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def parse(lines):
    grid = {}
    keys = {}
    starts = []
    for y, line in enumerate(lines):
        for x, cell in enumerate(line.rstrip("\n")):
            grid[(x, y)] = cell
            if cell == "@":
                starts.append((x, y))
            elif cell.islower():
                keys[cell] = (x, y)
    return grid, keys, starts


def split_vaults(grid, starts):
    if len(starts) != 1:
        return starts
    x, y = starts[0]
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            grid[(x + dx, y + dy)] = "#"
    new_starts = []
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        grid[(x + dx, y + dy)] = "@"
        new_starts.append((x + dx, y + dy))
    return new_starts


def reachable(grid, start, bits):
    queue = deque([(start, 0, 0)])
    seen = {start}
    found = {}
    while queue:
        (x, y), dist, doors = queue.popleft()
        for dx, dy in STEPS:
            nxt = (x + dx, y + dy)
            if nxt in seen:
                continue
            cell = grid.get(nxt, "#")
            if cell == "#":
                continue
            seen.add(nxt)
            need = doors
            if cell.isupper():
                bit = bits.get(cell.lower())
                if bit is None:
                    continue
                need |= bit
            if cell.islower() and nxt != start:
                found[cell] = (dist + 1, need, nxt)
                continue
            queue.append((nxt, dist + 1, need))
    return found


def shortest(grid, keys, starts):
    bits = {cell: 1 << index for index, cell in enumerate(sorted(keys))}
    full = (1 << len(bits)) - 1
    points = list(starts) + list(keys.values())
    edges = {point: reachable(grid, point, bits) for point in points}
    start = tuple(starts)
    heap = [(0, start, 0)]
    seen = set()
    while heap:
        dist, positions, mask = heapq.heappop(heap)
        state = (positions, mask)
        if state in seen:
            continue
        seen.add(state)
        if mask == full:
            return dist
        for index, position in enumerate(positions):
            for key, (steps, need, dest) in edges[position].items():
                if (need & mask) != need:
                    continue
                new_mask = mask | bits[key]
                if new_mask == mask and dest == position:
                    continue
                new_positions = list(positions)
                new_positions[index] = dest
                new_state = (tuple(new_positions), new_mask)
                if new_state not in seen:
                    heapq.heappush(heap, (dist + steps, new_state[0], new_state[1]))
    raise ValueError("no route collects every key")


def part_one(lines):
    grid, keys, starts = parse(lines)
    return shortest(grid, keys, starts)


def part_two(lines):
    grid, keys, starts = parse(lines)
    starts = split_vaults(grid, starts)
    return shortest(grid, keys, starts)


def main():
    lines = get_line_data("18")
    print(part_one(lines))
    print(part_two(lines))


if __name__ == "__main__":
    main()
