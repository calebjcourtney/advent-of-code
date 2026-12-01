from collections import defaultdict

from utils import get_line_data

TRILLION = 1_000_000_000_000


def parse(lines):
    reactions = {}
    for line in lines:
        sources, product = line.split(" => ")
        inputs = []
        for part in sources.split(", "):
            amount, chemical = part.split()
            inputs.append((int(amount), chemical))
        amount, chemical = product.split()
        reactions[chemical] = (int(amount), inputs)
    return reactions


def ore_for(reactions, fuel):
    needed = {"FUEL": fuel}
    surplus = defaultdict(int)
    ore = 0
    while needed:
        chemical, amount = needed.popitem()
        if chemical == "ORE":
            ore += amount
            continue
        used = min(surplus[chemical], amount)
        surplus[chemical] -= used
        amount -= used
        if amount == 0:
            continue
        made, inputs = reactions[chemical]
        batches = (amount + made - 1) // made
        surplus[chemical] += batches * made - amount
        for input_amount, input_chemical in inputs:
            needed[input_chemical] = needed.get(input_chemical, 0) + input_amount * batches
    return ore


def part_one(lines):
    return ore_for(parse(lines), 1)


def part_two(lines):
    reactions = parse(lines)
    low, high = 1, TRILLION
    while low < high:
        mid = (low + high + 1) // 2
        if ore_for(reactions, mid) <= TRILLION:
            low = mid
        else:
            high = mid - 1
    return low


def main():
    lines = get_line_data("14")
    print(part_one(lines))
    print(part_two(lines))


if __name__ == "__main__":
    main()
