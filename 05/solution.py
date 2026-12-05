import math
from collections import deque


def part_1(data, n):
    res = set()
    q = deque([(0, '0')])

    while q:
        lvl, x = q.popleft()

        if int(x) in res:
            continue

        if lvl > n:
            break

        res.add(int(x))

        for op in data:
            if op.isnumeric():
                t = str(int(x + op))
            elif '->' in op:
                args = op.split('->')
                t = x.replace(args[0], args[1])
            elif op[0] == '*':
                t = str(int(x) * int(op[1:]))
            elif op[0] == '/':
                t = str(int(x) // int(op[1:]))
            elif op == 'oct':
                t = oct(int(x))[2:]
            elif op == 'bksp':
                t = x[:-1]

                if len(t) == 0:
                    t = '0'

            if len(t) <= 4:
                q.append((lvl + 1, t))

    return sum(res)


def part_2(data):
    return part_1(data, math.inf)


def main():
    with open('in.txt', 'r') as file:
        data = [s[1:-1] for s in file.read().strip().split()]

    print('Part 1:', part_1(data, 3))
    print('Part 2:', part_2(data))


if __name__ == '__main__':
    main()