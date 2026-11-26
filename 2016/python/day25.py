from utils import get_line_data
from utils import timeit


STEP_LIMIT = 250_000


def resolve(token, registers):
    if token in registers:
        return registers[token]

    return int(token)


def clock_signal(program, a_value):
    registers = {"a": a_value, "b": 0, "c": 0, "d": 0}
    prog = [line.split() for line in program]
    seen = {}
    ip = 0
    expected = 0
    outputs = 0
    steps = 0

    while 0 <= ip < len(prog):
        steps += 1
        if steps > STEP_LIMIT:
            raise RuntimeError(f"step limit hit while testing a={a_value}")

        state = (ip, registers["a"], registers["b"], registers["c"], registers["d"])
        if state in seen:
            return outputs > seen[state]

        seen[state] = outputs

        op, *args = prog[ip]
        jumped = False
        if op == "cpy":
            if args[1] in registers:
                registers[args[1]] = resolve(args[0], registers)
        elif op == "inc":
            if args[0] in registers:
                registers[args[0]] += 1
        elif op == "dec":
            if args[0] in registers:
                registers[args[0]] -= 1
        elif op == "jnz":
            if resolve(args[0], registers) != 0:
                ip += resolve(args[1], registers)
                jumped = True
        elif op == "out":
            value = resolve(args[0], registers)
            if value != expected:
                return False
            expected ^= 1
            outputs += 1
        else:
            raise ValueError(f"unknown instruction: {op}")

        if not jumped:
            ip += 1

    return False


@timeit
def part_one(data):
    a_value = 0
    while not clock_signal(data, a_value):
        a_value += 1

    return a_value


@timeit
def main():
    data = get_line_data("25")
    print(part_one(data))


if __name__ == '__main__':
    main()
