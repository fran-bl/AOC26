def eval(data, h, w):
    base = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
        '.': 0,
        '#': 0
    }

    sum = 0

    for i in range(h):
        for j in range(w):
            sum += base[data[i][j]] * (1 + i + j * 1000)

    return sum


def part_1(data, G, h, w):
    def deduce(i, j):
        if G[(i, j)] != '.':
            return False

        dirs = [
            0 if (i, j - 1) not in G or G[(i, j - 1)] in ['|', 'J', '7', '#'] else 1,
            0 if (i - 1, j) not in G or G[(i - 1, j)] in ['-', 'J', 'L', '#'] else 1,
            0 if (i, j + 1) not in G or G[(i, j + 1)] in ['|', 'F', 'L', '#'] else 1,
            0 if (i + 1, j) not in G or G[(i + 1, j)] in ['-', 'F', '7', '#'] else 1
        ]

        if sum(dirs) > 2:
            for di, (dx, dy) in zip(range(4), [(0, -1), (-1, 0), (0, 1), (1, 0)]):
                if dirs[di]:
                    if G[(i + dx, j + dy)] == '.':
                        dirs[di] = 0

        match dirs:
            case [0, 1, 0, 1]: return '|'
            case [1, 0, 1, 0]: return '-'
            case [0, 0, 1, 1]: return 'F'
            case [1, 0, 0, 1]: return '7'
            case [0, 1, 1, 0]: return 'L'
            case [1, 1, 0, 0]: return 'J'
            case _: return False
    ch = 1

    while ch > 0:
        ch = 0

        for i in range(h):
            for j in range(w):
                res = deduce(i, j)

                if not res:
                    continue

                data[i][j] = res
                G[(i, j)] = res
                ch += 1

    return eval(data, h, w)


def part_2(data, G, h, w):
    l = h * w - sum(1 if v == '#' else 0 for v in G.values())
    start = None

    def get_tile(last, next, dir):
        li, lj = last
        ni, nj = next

        if li == ni: return '-'
        if lj == nj: return '|'

        di = ni - li
        dj = nj - lj

        match dir:
            case 'U':
                if dj == -1: return 'F'
                else: return '7'
            case 'D':
                if dj == -1: return 'L'
                else: return 'J'
            case 'R':
                if di == -1: return '7'
                else: return 'J'
            case 'L':
                if di == -1: return 'F'
                else: return 'L'

    def traverse(dir, i, j, visited, dist):
        nonlocal start, l

        if (i, j) not in G: return False

        if start and start[0] == i and start[1] == j:
            if (dist - 1) == l: return True
            else: return False
        if start is None: start = (i, j)

        match G[(i, j)]:
            case 'F':
                if dir == 'D': return traverse('L', i, j + 1, visited, dist + 1)
                elif dir == 'R': return traverse('U', i + 1, j, visited, dist + 1)
                else: return False
            case '7':
                if dir == 'D': return traverse('R', i, j - 1, visited, dist + 1)
                elif dir == 'L': return traverse('U', i + 1, j, visited, dist + 1)
                else: return False
            case 'L':
                if dir == 'U': return traverse('L', i, j + 1, visited, dist + 1)
                elif dir == 'R': return traverse('D', i - 1, j, visited, dist + 1)
                else: return False
            case 'J':
                if dir == 'U': return traverse('R', i, j - 1, visited, dist + 1)
                elif dir == 'L': return traverse('D', i - 1, j, visited, dist + 1)
                else: return False
            case '-':
                if dir == 'R': return traverse('R', i, j - 1, visited, dist + 1)
                elif dir == 'L': return traverse('L', i, j + 1, visited, dist + 1)
                else: return False
            case '|':
                if dir == 'U': return traverse('U', i + 1, j, visited, dist + 1)
                elif dir == 'D': return traverse('D', i - 1, j, visited, dist + 1)
                else: return False
            case '.':
                if (i, j) in visited: return False

                visited.add((i, j))

                match dir:
                    case 'R': last = (i, j + 1)
                    case 'L': last = (i, j - 1)
                    case 'U': last = (i - 1, j)
                    case 'D': last = (i + 1, j)

                check = False

                for d, (ni, nj) in zip(['D', 'U', 'R', 'L'], [(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)]):
                    print(dist)
                    if ni == last[0] and nj == last[1]:
                        continue

                    v = visited.copy()

                    check = traverse(d, ni, nj, v, dist + 1)

                    if check:
                        data[i][j] = get_tile(last, (ni, nj), d)
                        break

                return check
            case _:
                return False

    traverse('D', 0, 0, set(), 1)

    return eval(data, h, w)


def main():
    with open('in.txt', 'r') as file:
        data = [list(line.strip()) for line in file.readlines()]

        h, w = len(data), len(data[0])
        G = {}

        for i in range(h):
            for j in range(w):
                G[(i, j)] = data[i][j]

    print('Part 1:', part_1(data, G, h, w))
    #print('Part 2:', part_2(data, G, h, w)) TODO: shi 🅱️roke


if __name__ == '__main__':
    main()