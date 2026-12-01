import math
from collections import defaultdict

from utils import get_line_data


def asteroids(lines):
    found = []
    for y, line in enumerate(lines):
        for x, cell in enumerate(line):
            if cell == "#":
                found.append((x, y))
    return found


def direction(dx, dy):
    scale = math.gcd(dx, dy)
    return dx // scale, dy // scale


def visible_count(source, rocks):
    sx, sy = source
    return len({direction(x - sx, y - sy) for x, y in rocks if (x, y) != source})


def best_station(rocks):
    return max(rocks, key=lambda rock: visible_count(rock, rocks))


def part_one(lines):
    rocks = asteroids(lines)
    return visible_count(best_station(rocks), rocks)


def vaporized(lines):
    rocks = asteroids(lines)
    sx, sy = best_station(rocks)
    by_dir = defaultdict(list)
    for x, y in rocks:
        if (x, y) == (sx, sy):
            continue
        by_dir[direction(x - sx, y - sy)].append((x, y))

    def clockwise(delta):
        angle = math.atan2(delta[0], -delta[1])
        return angle if angle >= 0 else angle + 2 * math.pi

    ordered = sorted(by_dir, key=clockwise)
    for delta in ordered:
        by_dir[delta].sort(key=lambda point: abs(point[0] - sx) + abs(point[1] - sy))

    destroyed = []
    while len(destroyed) < len(rocks) - 1:
        for delta in ordered:
            if by_dir[delta]:
                destroyed.append(by_dir[delta].pop(0))
    return destroyed


def part_two(lines):
    x, y = vaporized(lines)[199]
    return x * 100 + y


def main():
    lines = get_line_data("10")
    print(part_one(lines))
    print(part_two(lines))


if __name__ == "__main__":
    main()
