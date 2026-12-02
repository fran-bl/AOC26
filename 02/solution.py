def part_1(data):
    wp = 'roygbv'
    curr = wp[0]
    sum = 0

    for c in data:
        curr_idx = wp.index(curr)
        next_idx = wp.index(c)

        if curr_idx == next_idx: sum += len(wp)
        elif curr_idx < next_idx: sum += next_idx - curr_idx
        else: sum += len(wp) - (curr_idx - next_idx)

        curr = c

    return sum


def part_2(data):
    return part_1(sorted(data, key='rvbgyo'.index))


def main():
    with open('in.txt', 'r') as file:
        data = file.read().strip()

    print('Part 1:', part_1(data))
    print('Part 2:', part_2(data))


if __name__ == '__main__':
    main()