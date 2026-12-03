from itertools import product


def part_1(map, h, w):
    num = 0

    for pair in product(range(h), range(w)):
        if pair in map:
            x, y = pair

            for d in range(1, w - x):
                if (x + d, y) in map and \
                   (x, y + d) in map and \
                   (x + d, y + d) in map:
                    num += 1

    return num


def part_2(map, h, w):
    num = 0
    
    for pair in product(range(h), range(w)):
        if pair in map:
            x, y = pair

            for d in range(1, w):
                for v in range(d):
                    if (x + d - v, y - v) in map and \
                       (x + v, y + d - v) in map and \
                       (x + d, y + d - 2 * v) in map:
                        num += 1

    return num


def main():
    with open('in.txt', 'r') as file:
        data = [line.strip() for line in file.readlines()]
        d = set()

        h, w = len(data), len(data[0])

        for i in range(h):
            for j in range(w):
                if data[i][j] == '#':
                    d.add((i, j))

    print('Part 1:', part_1(d, h, w))
    print('Part 2:', part_2(d, h, w))


if __name__ == '__main__':
    main()