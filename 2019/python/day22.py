from utils import get_line_data


def shuffle_coeffs(lines, deck):
    """Position transform new = (a * old + b) mod deck for one shuffle."""
    factor, offset = 1, 0
    for line in lines:
        if line.startswith("deal into new stack"):
            next_factor, next_offset = -1, -1
        elif line.startswith("cut"):
            amount = int(line.split()[-1])
            next_factor, next_offset = 1, -amount
        elif line.startswith("deal with increment"):
            amount = int(line.split()[-1])
            next_factor, next_offset = amount, 0
        else:
            raise ValueError(line)
        factor, offset = (next_factor * factor) % deck, (next_factor * offset + next_offset) % deck
    return factor, offset


def part_one(lines, deck=10007, card=2019):
    factor, offset = shuffle_coeffs(lines, deck)
    return (factor * card + offset) % deck


def part_two(lines, deck=119315717514047, times=101741582076661, position=2020):
    factor, offset = shuffle_coeffs(lines, deck)
    factor_n = pow(factor, times, deck)
    if factor == 1:
        offset_n = (offset * times) % deck
    else:
        offset_n = (offset * (factor_n - 1) * pow(factor - 1, -1, deck)) % deck
    return ((position - offset_n) * pow(factor_n, -1, deck)) % deck


def main():
    lines = get_line_data("22")
    print(part_one(lines))
    print(part_two(lines))


if __name__ == "__main__":
    main()
