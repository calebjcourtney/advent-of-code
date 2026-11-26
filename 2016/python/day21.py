from utils import get_line_data
from utils import timeit

import re


swap_position = re.compile(r"swap position (\d+) with position (\d+)")
swap_letter = re.compile(r"swap letter (\w+) with letter (\w+)")
rotate_left_op = re.compile(r"rotate left (\d+) steps?")
rotate_right_op = re.compile(r"rotate right (\d+) steps?")
rotate_position = re.compile(r"rotate based on position of letter (\w+)")
reverse_op = re.compile(r"reverse positions (\d+) through (\d+)")
move_op = re.compile(r"move position (\d+) to position (\d+)")


def rotate_left(code, steps):
    steps %= len(code)
    return code[steps:] + code[:steps]


def rotate_right(code, steps):
    steps %= len(code)
    return code[-steps:] + code[:-steps]


def rotate_on_letter(code, letter):
    index = code.index(letter)
    steps = index + 1
    if index >= 4:
        steps += 1
    return rotate_right(code, steps)


def inverse_rotate_on_letter(code, letter):
    found = None
    for steps in range(len(code)):
        candidate = rotate_left(code, steps)
        if rotate_on_letter(candidate, letter) == code:
            if found is not None:
                raise ValueError(f"ambiguous rotate inverse for {''.join(code)}")
            found = candidate

    if found is None:
        raise ValueError(f"no rotate inverse for {''.join(code)}")

    return found


def scramble_step(code, instruction):
    if match := swap_position.match(instruction):
        left, right = map(int, match.groups())
        code = code[:]
        code[left], code[right] = code[right], code[left]
        return code

    if match := swap_letter.match(instruction):
        left, right = match.groups()
        code = code[:]
        left_index, right_index = code.index(left), code.index(right)
        code[left_index], code[right_index] = code[right_index], code[left_index]
        return code

    if match := rotate_left_op.match(instruction):
        return rotate_left(code, int(match.group(1)))

    if match := rotate_right_op.match(instruction):
        return rotate_right(code, int(match.group(1)))

    if match := rotate_position.match(instruction):
        return rotate_on_letter(code, match.group(1))

    if match := reverse_op.match(instruction):
        start, end = map(int, match.groups())
        return code[:start] + code[start:end + 1][::-1] + code[end + 1:]

    if match := move_op.match(instruction):
        src, dst = map(int, match.groups())
        code = code[:]
        char = code.pop(src)
        code.insert(dst, char)
        return code

    raise ValueError(f"unknown instruction: {instruction}")


def unscramble_step(code, instruction):
    if swap_position.match(instruction) or swap_letter.match(instruction) or reverse_op.match(instruction):
        return scramble_step(code, instruction)

    if match := rotate_left_op.match(instruction):
        return rotate_right(code, int(match.group(1)))

    if match := rotate_right_op.match(instruction):
        return rotate_left(code, int(match.group(1)))

    if match := rotate_position.match(instruction):
        return inverse_rotate_on_letter(code, match.group(1))

    if match := move_op.match(instruction):
        src, dst = map(int, match.groups())
        code = code[:]
        char = code.pop(dst)
        code.insert(src, char)
        return code

    raise ValueError(f"unknown instruction: {instruction}")


def scramble(code, instructions):
    code = list(code)
    for instruction in instructions:
        code = scramble_step(code, instruction)
    return code


def unscramble(code, instructions):
    code = list(code)
    for instruction in reversed(instructions):
        code = unscramble_step(code, instruction)
    return code


@timeit
def part_one(instructions):
    return "".join(scramble("abcdefgh", instructions))


@timeit
def part_two(instructions):
    return "".join(unscramble("fbgdceah", instructions))


@timeit
def main():
    instructions = get_line_data("21")
    print(part_one(instructions))
    print(part_two(instructions))


if __name__ == '__main__':
    main()
