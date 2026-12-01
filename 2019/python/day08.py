from utils import get_data

WIDTH = 25
HEIGHT = 6


def layers_of(data, width, height):
    size = width * height
    return [data[index:index + size] for index in range(0, len(data), size)]


def part_one(data, width=WIDTH, height=HEIGHT):
    layer = min(layers_of(data, width, height), key=lambda layer: layer.count("0"))
    return layer.count("1") * layer.count("2")


def part_two(data, width=WIDTH, height=HEIGHT):
    layers = layers_of(data, width, height)
    pixels = []
    for index in range(width * height):
        for layer in layers:
            if layer[index] != "2":
                pixels.append(layer[index])
                break
    rows = []
    for y in range(height):
        row = "".join("#" if pixels[y * width + x] == "1" else " " for x in range(width))
        rows.append(row.rstrip())
    return "\n".join(rows)


def main():
    data = get_data("08").strip()
    print(part_one(data))
    print(part_two(data))


if __name__ == "__main__":
    main()
