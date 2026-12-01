from utils import get_line_data


def parse(lines):
    parent = {}
    for line in lines:
        center, orbiter = line.split(")")
        parent[orbiter] = center
    return parent


def part_one(lines):
    parent = parse(lines)
    total = 0
    for body in list(parent):
        while body in parent:
            body = parent[body]
            total += 1
    return total


def part_two(lines):
    parent = parse(lines)

    def chain(body):
        path = []
        while body in parent:
            body = parent[body]
            path.append(body)
        return path

    you = chain("YOU")
    san = {body: index for index, body in enumerate(chain("SAN"))}
    for steps, body in enumerate(you):
        if body in san:
            return steps + san[body]
    raise ValueError("no route between YOU and SAN")


def main():
    lines = get_line_data("06")
    print(part_one(lines))
    print(part_two(lines))


if __name__ == "__main__":
    main()
