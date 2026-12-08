import math


def part_1(seed, start, length):
    def source(idx):
        if 1 <= idx <= len(seed):
            return idx

        a = math.ceil((-1 + math.sqrt(1 + 8 * (idx - len(seed)))) / 2)
        off = int(a * (a + 1) / 2 + len(seed) - idx)

        return source(a + off)

    return ''.join([seed[at - 1] for at in [source(idx) for idx in range(start, start + length)]])


def part_2(seed, start, length):
    return part_1(seed, start + 100000000000000, length)


def main():
    with open('in.txt', 'r') as file:
        seed = file.readline().strip().split()[1]
        start = int(file.readline().strip().split()[2])
        length = int(file.readline().strip().split()[2])

    print('Part 1:', part_1(seed, start, length))
    print('Part 2:', part_2(seed, start, length))


if __name__ == '__main__':
    main()