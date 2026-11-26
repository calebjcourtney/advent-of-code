from utils import get_line_data
from utils import timeit


REGISTERS = {'a', 'b', 'c', 'd'}


def resolve(token, registers):
    if token in REGISTERS:
        return registers[token]
    return int(token)


def toggle(instruction):
    if len(instruction) == 2:
        instruction[0] = "dec" if instruction[0] == "inc" else "inc"
    elif len(instruction) == 3:
        instruction[0] = "cpy" if instruction[0] == "jnz" else "jnz"


def apply_multiply(prog, ip, registers):
    if ip + 6 > len(prog):
        return False

    copy, inc, dec_y, jnz_y, dec_z, jnz_z = prog[ip:ip + 6]
    ops = [copy[0], inc[0], dec_y[0], jnz_y[0], dec_z[0], jnz_z[0]]
    if ops != ["cpy", "inc", "dec", "jnz", "dec", "jnz"]:
        return False
    if [len(instr) for instr in (copy, inc, dec_y, jnz_y, dec_z, jnz_z)] != [3, 2, 2, 3, 2, 3]:
        return False

    source, y_reg = copy[1], copy[2]
    acc = inc[1]
    if dec_y[1] != y_reg or jnz_y[1] != y_reg or jnz_y[2] != "-2":
        return False

    z_reg = dec_z[1]
    if jnz_z[1] != z_reg or jnz_z[2] != "-5":
        return False
    if not {y_reg, acc, z_reg} <= REGISTERS or len({y_reg, acc, z_reg}) != 3:
        return False
    if source in {y_reg, acc, z_reg}:
        return False

    x_val = resolve(source, registers)
    z_val = registers[z_reg]
    if x_val <= 0 or z_val <= 0:
        return False

    registers[acc] += x_val * z_val
    registers[y_reg] = 0
    registers[z_reg] = 0
    return True


def run(program, registers):
    prog = [line.split() for line in program]
    ip = 0
    while 0 <= ip < len(prog):
        if apply_multiply(prog, ip, registers):
            ip += 6
            continue

        op, *args = prog[ip]
        jumped = False
        if op == "cpy":
            if args[1] in REGISTERS:
                registers[args[1]] = resolve(args[0], registers)
        elif op == "inc":
            if args[0] in REGISTERS:
                registers[args[0]] += 1
        elif op == "dec":
            if args[0] in REGISTERS:
                registers[args[0]] -= 1
        elif op == "jnz":
            if resolve(args[0], registers) != 0:
                ip += resolve(args[1], registers)
                jumped = True
        elif op == "tgl":
            target = ip + resolve(args[0], registers)
            if 0 <= target < len(prog):
                toggle(prog[target])
        else:
            raise ValueError(f"unknown instruction: {op}")

        if not jumped:
            ip += 1

    return registers["a"]


@timeit
def part_one(data):
    return run(data, {"a": 7, "b": 0, "c": 0, "d": 0})


@timeit
def part_two(data):
    return run(data, {"a": 12, "b": 0, "c": 0, "d": 0})


@timeit
def main():
    data = get_line_data("23")
    print(part_one(data))
    print(part_two(data))


if __name__ == '__main__':
    main()
