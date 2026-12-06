import math
from collections import deque


def part_1(V):
    def bfs(c):
        seen = set()
        diag = set()
        q = deque([(1, c)])

        while q:
            d_u, u = q.popleft()

            if u in seen:
                continue

            seen.add(u)

            if d == d_u:
                diag.add(u)
                continue

            for nbr in V[u]:
                q.append((d_u + 1, nbr))

        return diag
    
    d = int(math.sqrt(len(V.keys())))
    corners = [k for k, v in V.items() if len(v) == 2]
    diags = [bfs(c) for c in corners]

    for i in range(3):
        res = diags[i] & diags[i + 1]

        if len(res) == 1:
            return list(res)[0]


def part_2(V):
    def bfs(s, e):
        seen = set()
        q = deque([(0, s)])

        while q:
            d_u, u = q.popleft()

            if u == e:
                return d_u

            if u in seen:
                continue

            seen.add(u)

            for nbr in V[u]:
                q.append((d_u + 1, nbr))

    def seg_points(p1, p2):
        dx = (p2[0] > p1[0]) - (p2[0] < p1[0])
        dy = (p2[1] > p1[1]) - (p2[1] < p1[1])
        steps = int(abs(p2[0] - p1[0]))

        return [(int(p1[0]) + i * dx, int(p1[1]) + i * dy) for i in range(steps + 1)]

    segs = []

    for c in [k for k, v in V.items() if len(v) == 2] + [2026]:
        anchors = [(x + y, x - y, bfs(a, c)) for a, x, y in [(1, 47, 30), (2, 29, 59), (3, 56, 35)]]

        u_min = max(u - d for u, _, d in anchors)
        u_max = min(u + d for u, _, d in anchors)
        v_min = max(v - d for _, v, d in anchors)
        v_max = min(v + d for _, v, d in anchors)

        points = []

        for u in [u_min] if u_min == u_max else [u_min, u_max]:
            for v in [v_min] if v_min == v_max else [v_min, v_max]:
                if all(max(abs(u - ui), abs(v - vi)) == di for ui, vi, di in anchors):
                    points.append(((u + v) // 2, (u - v) // 2))

        segs.append((points, bfs(c, 2026)))

    return [(gx, gy) for gx, gy in seg_points(*segs[-1][0]) \
            if all(any(abs(gx - px) + abs(gy - py) == d for px, py in pool) \
            for pool, d in [(seg_points(*seg), d) for seg, d in segs[:-1]])]
            

def main():
    with open('in.txt', 'r') as file:
        V = {}
        lines = file.readlines()

        for line in lines:
            u, nbrs = line.strip().split('-')

            u = int(u)
            nbrs = set(map(int, nbrs.split(',')))

            V.setdefault(u, set()).update(nbrs)

            for nbr in nbrs:
                V.setdefault(nbr, set()).add(u)

    print('Part 1:', part_1(V))
    print('Part 2:', part_2(V))


if __name__ == '__main__':
    main()