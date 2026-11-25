from utils import get_line_data
from utils import timeit
from utils import get_nums


def parse_data(data):
    shape_areas = []
    regions = []
    index = 0

    while index < len(data):
        line = data[index]
        if line[0].isdigit() and "x" not in line:
            area = 0
            index += 1
            while index < len(data) and not data[index][0].isdigit():
                area += data[index].count("#")
                index += 1
            shape_areas.append(area)
        else:
            width, height, *quantities = get_nums(line)
            regions.append((width, height, quantities))
            index += 1

    return shape_areas, regions


def region_can_fit(shape_areas, region):
    width, height, quantities = region
    present_area = sum(count * shape_areas[shape_index] for shape_index, count in enumerate(quantities))
    return present_area <= width * height


@timeit
def main():
    data = get_line_data("12")
    shape_areas, regions = parse_data(data)

    count = sum(region_can_fit(shape_areas, region) for region in regions)
    print(count)
