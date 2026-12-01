import math
import re

from utils import get_line_data


def parse(lines):
    return [list(map(int, re.findall(r"-?\d+", line))) for line in lines]


def step_axis(pos, vel):
    for i in range(len(pos)):
        for j in range(len(pos)):
            if pos[i] < pos[j]:
                vel[i] += 1
            elif pos[i] > pos[j]:
                vel[i] -= 1
    for i in range(len(pos)):
        pos[i] += vel[i]


def energy(moons, velocities):
    total = 0
    for pos, vel in zip(moons, velocities):
        total += sum(abs(value) for value in pos) * sum(abs(value) for value in vel)
    return total


def simulate(lines, steps):
    moons = parse(lines)
    velocities = [[0, 0, 0] for _ in moons]
    for _ in range(steps):
        for axis in range(3):
            positions = [moon[axis] for moon in moons]
            speeds = [vel[axis] for vel in velocities]
            step_axis(positions, speeds)
            for index, moon in enumerate(moons):
                moon[axis] = positions[index]
                velocities[index][axis] = speeds[index]
    return energy(moons, velocities)


def axis_period(positions):
    pos = list(positions)
    vel = [0] * len(pos)
    initial = (tuple(pos), tuple(vel))
    steps = 0
    while True:
        steps += 1
        step_axis(pos, vel)
        if (tuple(pos), tuple(vel)) == initial:
            return steps


def part_one(lines, steps=1000):
    return simulate(lines, steps)


def part_two(lines):
    moons = parse(lines)
    periods = [axis_period([moon[axis] for moon in moons]) for axis in range(3)]
    return math.lcm(*periods)


def main():
    lines = get_line_data("12")
    print(part_one(lines))
    print(part_two(lines))


if __name__ == "__main__":
    main()
