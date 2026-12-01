import math
from collections import Counter


def part_1(data):
    ctr = Counter(data)

    return math.prod(num for num, _ in ctr.most_common(3))


def part_2(data):
    ctr = Counter(data)

    return math.prod(num for num, _ in ctr.most_common()[-3:])


def main():
    with open('in.txt', 'r') as file:
        data = list(map(int, file.readlines()))

    print('Part 1:', part_1(data))
    print('Part 2:', part_2(data))


if __name__ == '__main__':
    main()