from utils import get_line_data
from utils import timeit
from utils import Point
from utils import get_nums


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


@timeit
def main():
    data = get_line_data("07")
    betweens, registers, relatives = parse_data(data)
    locations = find_locations(betweens, registers, relatives)

    p1_result = locations['SHOVEL']
    print(p1_result)
