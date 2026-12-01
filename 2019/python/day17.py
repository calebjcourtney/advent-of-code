from intcode import Intcode
from utils import get_data

DIRECTIONS = [(0, -1), (1, 0), (0, 1), (-1, 0)]
ROBOT = {"^": 0, ">": 1, "v": 2, "<": 3}


def camera(program):
    machine = Intcode(program)
    machine.run()
    return "".join(chr(code) for code in machine.outputs)


def parse_map(text):
    grid = set()
    robot = None
    facing = None
    for y, line in enumerate(text.splitlines()):
        for x, cell in enumerate(line):
            if cell == "#":
                grid.add((x, y))
            elif cell in ROBOT:
                grid.add((x, y))
                robot = (x, y)
                facing = ROBOT[cell]
    return grid, robot, facing


def part_one(program):
    grid, _, _ = parse_map(camera(program))
    total = 0
    for x, y in grid:
        if all((x + dx, y + dy) in grid for dx, dy in DIRECTIONS):
            total += x * y
    return total


def path_tokens(grid, robot, facing):
    x, y = robot
    tokens = []
    while True:
        dx, dy = DIRECTIONS[facing]
        if (x + dx, y + dy) in grid:
            steps = 0
            while (x + dx, y + dy) in grid:
                x += dx
                y += dy
                steps += 1
            tokens.append(str(steps))
            continue
        left = (facing - 1) % 4
        right = (facing + 1) % 4
        if (x + DIRECTIONS[left][0], y + DIRECTIONS[left][1]) in grid:
            tokens.append("L")
            facing = left
        elif (x + DIRECTIONS[right][0], y + DIRECTIONS[right][1]) in grid:
            tokens.append("R")
            facing = right
        else:
            return tokens


def compress(tokens):
    text = ",".join(tokens)
    cache = {}

    def search(index, funcs, main_len):
        key = (index, funcs, main_len)
        if key in cache:
            return cache[key]

        result = None
        if main_len > 20:
            result = None
        elif index >= len(text):
            result = ([], funcs)
        elif text[index] == ",":
            result = search(index + 1, funcs, main_len)
        else:
            for name, func in funcs:
                end = index + len(func)
                if text.startswith(func, index) and (end == len(text) or text[end] == ","):
                    added = 1 if main_len == 0 else 2
                    found = search(end, funcs, main_len + added)
                    if found is not None:
                        suffix, final_funcs = found
                        result = ([name] + suffix, final_funcs)
                        break
            if result is None and len(funcs) < 3:
                name = "ABC"[len(funcs)]
                built = []
                candidates = []
                for part in text[index:].split(","):
                    built.append(part)
                    func = ",".join(built)
                    if len(func) > 20:
                        break
                    candidates.append(func)
                added = 1 if main_len == 0 else 2
                for func in reversed(candidates):
                    found = search(index + len(func), funcs + ((name, func),), main_len + added)
                    if found is not None:
                        suffix, final_funcs = found
                        result = ([name] + suffix, final_funcs)
                        break

        cache[key] = result
        return result

    found = search(0, (), 0)
    if found is None:
        raise ValueError(f"could not compress path: {text}")

    main, funcs = found
    routines = [func for _, func in funcs]
    while len(routines) < 3:
        routines.append("R,1")
    expanded = ",".join(dict(funcs)[name] for name in main)
    if expanded != text:
        raise ValueError("compressed path does not match the scaffold walk")
    return ",".join(main), routines


def part_two(program):
    text = camera(program)
    grid, robot, facing = parse_map(text)
    main, routines = compress(path_tokens(grid, robot, facing))
    machine = Intcode(program)
    machine.mem[0] = 2
    payload = "\n".join([main, *routines, "n"]) + "\n"
    for char in payload:
        machine.add_input(ord(char))
    machine.run()
    dust = [value for value in machine.outputs if value > 127]
    if not dust:
        message = "".join(chr(value) for value in machine.outputs if value < 128)
        raise RuntimeError(message)
    return dust[-1]


def main():
    program = get_data("17")
    print(part_one(program))
    print(part_two(program))


if __name__ == "__main__":
    main()
