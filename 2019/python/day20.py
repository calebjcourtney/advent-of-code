from collections import defaultdict, deque

from utils import get_data

STEPS = ((0, -1), (0, 1), (-1, 0), (1, 0))


def parse(text):
    lines = text.splitlines()
    width = max(len(line) for line in lines)
    lines = [line.ljust(width) for line in lines]
    height = len(lines)
    labels = defaultdict(list)

    for y in range(height):
        for x in range(width):
            if lines[y][x] != ".":
                continue
            for dx, dy in STEPS:
                lx, ly = x + dx, y + dy
                if not (0 <= lx < width and 0 <= ly < height) or not lines[ly][lx].isalpha():
                    continue
                lx2, ly2 = lx + dx, ly + dy
                first, second = lines[ly][lx], lines[ly2][lx2]
                if dx < 0 or dy < 0:
                    label = second + first
                else:
                    label = first + second
                outer = x <= 2 or y <= 2 or x >= width - 3 or y >= height - 3
                labels[label].append((x, y, outer))

    open_tiles = {(x, y) for y, line in enumerate(lines) for x, cell in enumerate(line) if cell == "."}
    return open_tiles, labels


def connections(labels):
    start = labels["AA"][0][:2]
    end = labels["ZZ"][0][:2]
    links = {}
    for label, entries in labels.items():
        if label in ("AA", "ZZ"):
            continue
        (x1, y1, outer1), (x2, y2, outer2) = entries
        links[(x1, y1)] = (x2, y2, outer1)
        links[(x2, y2)] = (x1, y1, outer2)
    return start, end, links


def neighbors(open_tiles, x, y):
    for dx, dy in STEPS:
        nxt = (x + dx, y + dy)
        if nxt in open_tiles:
            yield nxt


def part_one(text):
    open_tiles, labels = parse(text)
    start, end, links = connections(labels)
    queue = deque([(start, 0)])
    seen = {start}
    while queue:
        pos, dist = queue.popleft()
        if pos == end:
            return dist
        x, y = pos
        for nxt in neighbors(open_tiles, x, y):
            if nxt not in seen:
                seen.add(nxt)
                queue.append((nxt, dist + 1))
        if pos in links:
            dest = links[pos][:2]
            if dest not in seen:
                seen.add(dest)
                queue.append((dest, dist + 1))
    raise ValueError("no path through the maze")


def part_two(text, max_level=100):
    open_tiles, labels = parse(text)
    start, end, links = connections(labels)
    queue = deque([(start, 0, 0)])
    seen = {(start, 0)}
    while queue:
        pos, level, dist = queue.popleft()
        if pos == end and level == 0:
            return dist
        x, y = pos
        for nxt in neighbors(open_tiles, x, y):
            state = (nxt, level)
            if state not in seen:
                seen.add(state)
                queue.append((nxt, level, dist + 1))
        if pos not in links:
            continue
        dest_x, dest_y, outer = links[pos]
        if outer:
            if level == 0:
                continue
            next_level = level - 1
        else:
            next_level = level + 1
        if next_level > max_level:
            continue
        state = ((dest_x, dest_y), next_level)
        if state not in seen:
            seen.add(state)
            queue.append(((dest_x, dest_y), next_level, dist + 1))
    raise ValueError("no path through the recursive maze")


def main():
    text = get_data("20")
    print(part_one(text))
    print(part_two(text))


if __name__ == "__main__":
    main()
