from utils import get_line_data
from utils import timeit

from collections import defaultdict
import re

PATTERN = re.compile(r"(\w+) (inc|dec) (-?\d+) if (\w+) (.*) (-?\d+)")


@timeit
def solve(data):
    highest_value = 0
    registers = defaultdict(int)
    for line in data:
        match = PATTERN.match(line)
        target, op, op_amount, condition_target, condition, condition_amount = match.groups()
        op_amount = int(op_amount)

        if eval(f"{registers[condition_target]} {condition} {condition_amount}"):
            registers[target] += op_amount if op == "inc" else -op_amount
            highest_value = max(highest_value, max(registers.values()))

    return max(registers.values()), highest_value


@timeit
def main():
    data = get_line_data("08")

    p1_result, p2_result = solve(data)
    print(p1_result)
    print(p2_result)
