from intcode import Intcode
from utils import get_data


def play(program, free=False):
    machine = Intcode(program)
    if free:
        machine.mem[0] = 2

    score = 0
    ball_x = paddle_x = 0
    tiles = {}
    while not machine.halted:
        machine.run()
        while len(machine.outputs) >= 3:
            x = machine.outputs.popleft()
            y = machine.outputs.popleft()
            tile = machine.outputs.popleft()
            if x == -1 and y == 0:
                score = tile
            else:
                tiles[(x, y)] = tile
                if tile == 3:
                    paddle_x = x
                elif tile == 4:
                    ball_x = x
        if free and machine.waiting:
            machine.add_input((ball_x > paddle_x) - (ball_x < paddle_x))

    if free:
        return score
    return sum(tile == 2 for tile in tiles.values())


def part_one(program):
    return play(program, free=False)


def part_two(program):
    return play(program, free=True)


def main():
    program = get_data("13")
    print(part_one(program))
    print(part_two(program))


if __name__ == "__main__":
    main()
