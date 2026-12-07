from utils import get_line_data
from utils import timeit
from utils import Point
from utils import get_nums

import numpy as np


def parse_data(lines):
    registers = []
    relatives = []
    betweens = []
    for line in lines:
        if "is at" in line:
            register = line.split()[0]
            coords = get_nums(line)
            coords = Point(coords[0], coords[1])
            registers.append((register, coords))
        if "from" in line:
            # DQNPK is -44,+161 from KNRBM
            register, _, _, _, relative = line.split()
            nums = get_nums(line)
            relatives.append((register, Point(nums[0], nums[1]), relative))
            relatives.append((relative, Point(-nums[0], -nums[1]), register))
        if "between" in line:
            # R is between RW and NJ
            register, _, _, first, _, second = line.split()
            betweens.append((register, first, second))

    return betweens, registers, relatives


def find_locations(betweens, registers, relatives):
    points = {}
    for register, coords in registers:
        points[register] = coords

    while len(points) < len(betweens) + len(relatives) + len(registers):
        for register, point, relative in relatives:
            if relative not in points:
                continue
            points[register] = points[relative] + point
        for register, first, second in betweens:
            if first not in points or second not in points:
                continue
            mid = points[first] + points[second]
            points[register] = Point(mid.x // 2, mid.y // 2)

        if points.get('SHOVEL') is not None:
            break

    return points


def location_names(betweens, registers, relatives):
    names = {name for name, _ in registers}
    names.update(name for name, _, _ in relatives)
    names.update(base for _, _, base in relatives)
    names.update(mid for mid, _, _ in betweens)
    names.update(first for _, first, _ in betweens)
    names.update(second for _, _, second in betweens)

    return sorted(names)


def equation_rows(names, index, betweens, registers, relatives, axis):
    rows = []
    values = []

    def add(terms, value):
        row = np.zeros(len(names))
        for name, coeff in terms:
            row[index[name]] += coeff
        rows.append(row)
        values.append(value)

    for name, point in registers:
        add([(name, 1)], point.x if axis == "x" else point.y)

    for name, delta, base in relatives:
        amount = delta.x if axis == "x" else delta.y
        add([(name, 1), (base, -1)], amount)

    for mid, first, second in betweens:
        add([(mid, 2), (first, -1), (second, -1)], 0)

    return np.vstack(rows), np.array(values, dtype=float)


def solve_axis(names, index, betweens, registers, relatives, axis):
    rows, values = equation_rows(names, index, betweens, registers, relatives, axis)
    solution, *_ = np.linalg.lstsq(rows, values, rcond=None)
    _, singular, components = np.linalg.svd(rows, full_matrices=True)
    rank = int(np.sum(singular > 1e-8))
    nullspace = components[rank:]

    determined = {}
    for i, value in enumerate(solution):
        if nullspace.size and np.max(np.abs(nullspace[:, i])) > 1e-8:
            continue
        determined[i] = int(round(value))
    return determined


def solve_locations(betweens, registers, relatives):
    names = location_names(betweens, registers, relatives)
    index = {name: i for i, name in enumerate(names)}
    xs = solve_axis(names, index, betweens, registers, relatives, "x")
    ys = solve_axis(names, index, betweens, registers, relatives, "y")
    return {
        name: Point(xs[i], ys[i])
        for i, name in enumerate(names)
        if i in xs and i in ys
    }


@timeit
def main():
    data = get_line_data("07")
    betweens, registers, relatives = parse_data(data)
    locations = find_locations(betweens, registers, relatives)

    p1_result = locations['SHOVEL']
    print(",".join(map(str, p1_result)))

    p2_result = solve_locations(betweens, registers, relatives)['X']
    print(",".join(map(str, p2_result)))
