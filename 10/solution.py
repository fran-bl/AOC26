import heapq
from collections import deque


def bfs(G, start):
    dists = {}
    seen = set()
    q = deque([(0, start)])

    while q:
        d, c = q.popleft()

        if c in G and G[c] == '#':
            continue

        if c in seen:
            continue

        seen.add(c)
        dists[c] = d

        for dir in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            q.append((d + 1, (c[0] + dir[0], c[1] + dir[1])))

    return dists


def astar(start, end, maps):
    seen = set()
    q = [(max(maps[i][start[i]] for i in range(len(start))), 0, start)]

    while q:
        _, d, c = heapq.heappop(q)

        if c in seen:
            continue

        seen.add(c)

        if all(c[i][0] == end[i][0] and c[i][1] == end[i][1] for i in range(len(c))):
            return d

        for dir in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            n = tuple((c[i][0] + dir[0], c[i][1] + dir[1]) if (c[i][0] + dir[0], c[i][1] + dir[1]) in maps[i] else c[i] for i in range(len(c)))
            h = max(maps[i][n[i]] for i in range(len(c)))

            heapq.heappush(q, (d + h + 1, d + 1, n))


def part_1(graphs, robots, shelters):
    res = 1

    for G, rob, sh in zip(graphs, robots, shelters):
        t = 0

        for r, s in zip(rob, sh):
            t += bfs(G, s)[r]

        res *= t

    return res


def part_2(graphs, robots, shelters):
    res = 1

    for G, rob, sh in zip(graphs, robots, shelters):
        maps = []

        for r, s in zip(rob, sh):
            maps.append(bfs(G, s))

        res *= astar(tuple(tuple(r) for r in rob), tuple(tuple(s) for s in sh), maps)

    return res


def main():
    with open('in.txt', 'r') as file:
        regions = [reg.split('\n') for reg in file.read().strip().split('\n\n')]
        graphs = []
        robots = []
        shelters = []

        for reg in regions:
            G = {}
            rob = []
            sh = []

            for i in range(len(reg)):
                for j in range(len(reg[0])):
                    G[(i, j)] = reg[i][j]

                    if reg[i][j] == '@':
                        rob.append((i, j))
                    elif reg[i][j] == 'S':
                        sh.append((i, j))

            graphs.append(G)
            robots.append(rob)
            shelters.append(sh)

    print('Part 1:', part_1(graphs, robots, shelters))
    print('Part 2:', part_2(graphs, robots, shelters))


if __name__ == '__main__':
    main()