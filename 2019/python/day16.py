from utils import get_data


def phase(nums):
    output = []
    length = len(nums)
    for position in range(length):
        step = position + 1
        total = 0
        index = position
        while index < length:
            total += sum(nums[index:min(length, index + step)])
            index += step * 2
            total -= sum(nums[index:min(length, index + step)])
            index += step * 2
        output.append(abs(total) % 10)
    return output


def part_one(signal, rounds=100):
    nums = [int(char) for char in signal.strip()]
    for _ in range(rounds):
        nums = phase(nums)
    return int("".join(map(str, nums[:8])))


def part_two(signal, rounds=100):
    signal = signal.strip()
    offset = int(signal[:7])
    nums = [int(char) for char in signal] * 10000
    if offset < len(nums) // 2:
        raise ValueError("offset is not in the second half of the signal")
    nums = nums[offset:]
    for _ in range(rounds):
        total = 0
        for index in range(len(nums) - 1, -1, -1):
            total += nums[index]
            nums[index] = total % 10
    return int("".join(map(str, nums[:8])))


def main():
    signal = get_data("16")
    print(part_one(signal))
    print(part_two(signal))


if __name__ == "__main__":
    main()
