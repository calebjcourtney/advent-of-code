from utils import get_line_data

STEPS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def parse(lines):
    bugs = set()
    for y, line in enumerate(lines):
        for x, cell in enumerate(line):
            if cell == "#":
                bugs.add((x, y))
    return bugs


def rating(bugs):
    value = 0
    for y in range(5):
        for x in range(5):
            if (x, y) in bugs:
                value += 1 << (y * 5 + x)
    return value


def adjacent(bugs, x, y):
    return sum((x + dx, y + dy) in bugs for dx, dy in STEPS)


def part_one(lines):
    bugs = parse(lines)
    seen = set()
    while True:
        score = rating(bugs)
        if score in seen:
            return score
        seen.add(score)
        nxt = set()
        for y in range(5):
            for x in range(5):
                count = adjacent(bugs, x, y)
                if (x, y) in bugs and count == 1:
                    nxt.add((x, y))
                elif (x, y) not in bugs and count in (1, 2):
                    nxt.add((x, y))
        bugs = nxt


def neighbors(x, y, level):
    found = []
    for dx, dy in STEPS:
        nx, ny = x + dx, y + dy
        if (nx, ny) == (2, 2):
            if dx == 1:
                found.extend((0, i, level + 1) for i in range(5))
            elif dx == -1:
                found.extend((4, i, level + 1) for i in range(5))
            elif dy == 1:
                found.extend((i, 0, level + 1) for i in range(5))
            else:
                found.extend((i, 4, level + 1) for i in range(5))
        elif nx < 0:
            found.append((1, 2, level - 1))
        elif nx > 4:
            found.append((3, 2, level - 1))
        elif ny < 0:
            found.append((2, 1, level - 1))
        elif ny > 4:
            found.append((2, 3, level - 1))
        else:
            found.append((nx, ny, level))
    return found


def part_two(lines, minutes=200):
    bugs = {(x, y, 0) for x, y in parse(lines) if (x, y) != (2, 2)}
    for _ in range(minutes):
        counts = {}
        for bug in bugs:
            for nxt in neighbors(*bug):
                counts[nxt] = counts.get(nxt, 0) + 1
        bugs = {
            cell
            for cell, count in counts.items()
            if count == 1 or (count == 2 and cell not in bugs)
        }
    return len(bugs)


def main():
    lines = get_line_data("24")
    print(part_one(lines))
    print(part_two(lines))


if __name__ == "__main__":
    main()
