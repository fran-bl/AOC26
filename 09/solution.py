from collections import deque
from itertools import combinations


PIPE_PORTS = {
    '|': {(-1, 0), (1, 0)},
    '-': {(0, -1), (0, 1)},
    'F': {(1, 0), (0, 1)},
    '7': {(1, 0), (0, -1)},
    'L': {(-1, 0), (0, 1)},
    'J': {(-1, 0), (0, -1)}
}

PORTS_PIPE = {
    frozenset({(-1, 0), (1, 0)}): '|',
    frozenset({(0, -1), (0, 1)}): '-',
    frozenset({(1, 0), (0, 1)}): 'F',
    frozenset({(1, 0), (0, -1)}): '7',
    frozenset({(-1, 0), (0, 1)}): 'L',
    frozenset({(-1, 0), (0, -1)}): 'J'
}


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
    dots = sorted(pos for pos, tile in G.items() if tile == '.')
    dot_id = {pos: i for i, pos in enumerate(dots)}
    open_count = sum(tile != '#' for tile in G.values())
    fixed = {pos for pos, tile in G.items() if tile in PIPE_PORTS}
    fixed_neighbors = {pos: set() for pos in fixed}
    fixed_endpoints = {pos: [] for pos in fixed}

    for i, j in fixed:
        for di, dj in PIPE_PORTS[G[(i, j)]]:
            neighbor = (i + di, j + dj)
            tile = G.get(neighbor, '#')

            if tile == '.':
                fixed_endpoints[(i, j)].append((neighbor, (i, j)))
            elif tile in PIPE_PORTS:
                fixed_neighbors[(i, j)].add(neighbor)

    edges = []
    forced_edges = []
    seen = set()
    for start in fixed:
        if start in seen:
            continue

        component = []
        endpoints = []
        stack = [start]
        seen.add(start)

        while stack:
            pos = stack.pop()
            component.append(pos)
            endpoints.extend(fixed_endpoints[pos])

            for neighbor in fixed_neighbors[pos]:
                if neighbor not in seen:
                    seen.add(neighbor)
                    stack.append(neighbor)

        if len(endpoints) == 0 and len(component) == open_count:
            return eval(data, h, w)

        (a, neighbor_a), (b, neighbor_b) = endpoints
        edge_id = len(edges)
        edges.append((dot_id[a], dot_id[b], len(component), neighbor_a, neighbor_b))
        forced_edges.append(edge_id)

    for i, j in dots:
        for di, dj in ((1, 0), (0, 1)):
            neighbor = (i + di, j + dj)

            if G.get(neighbor) == '.':
                edges.append((dot_id[(i, j)], dot_id[neighbor], 0, neighbor, (i, j)))

    incident = [[] for _ in dots]

    for edge_id, (a, b, _, _, _) in enumerate(edges):
        incident[a].append(edge_id)
        incident[b].append(edge_id)

    state = [0] * len(edges)
    selected_count = [0] * len(dots)
    unknown_count = [len(edge_ids) for edge_ids in incident]
    edge_trail = []
    dsu_parent = list(range(len(dots)))
    dsu_size = [1] * len(dots)
    dsu_cells = [1] * len(dots)
    dsu_trail = []
    solved = False

    def find(node):
        while dsu_parent[node] != node:
            node = dsu_parent[node]

        return node

    def join(a, b, weight):
        root_a, root_b = find(a), find(b)
        if root_a == root_b:
            old_cells = dsu_cells[root_a]
            dsu_trail.append((0, root_a, old_cells))
            dsu_cells[root_a] += weight

            if dsu_cells[root_a] == open_count:
                return 1
            
            return -1

        if dsu_size[root_a] < dsu_size[root_b]:
            root_a, root_b = root_b, root_a

        dsu_trail.append((1, root_b, root_a, dsu_size[root_a], dsu_cells[root_a]))
        dsu_parent[root_b] = root_a
        dsu_size[root_a] += dsu_size[root_b]
        dsu_cells[root_a] += dsu_cells[root_b] + weight

        return 0

    def rollback(edge_mark, dsu_mark):
        while len(edge_trail) > edge_mark:
            edge_id = edge_trail.pop()
            a, b = edges[edge_id][:2]

            if state[edge_id] == 1:
                selected_count[a] -= 1
                selected_count[b] -= 1

            unknown_count[a] += 1
            unknown_count[b] += 1
            state[edge_id] = 0

        while len(dsu_trail) > dsu_mark:
            change = dsu_trail.pop()

            if change[0] == 0:
                _, root, old_cells = change
                dsu_cells[root] = old_cells
            else:
                _, child, root, old_size, old_cells = change
                dsu_parent[child] = child
                dsu_size[root] = old_size
                dsu_cells[root] = old_cells

    def assign(edge_id, value, queue):
        nonlocal solved

        if state[edge_id] != 0:
            return state[edge_id] == value

        state[edge_id] = value
        edge_trail.append(edge_id)
        a, b, weight, _, _ = edges[edge_id]

        for node in (a, b):
            unknown_count[node] -= 1

            if value == 1:
                selected_count[node] += 1

                if selected_count[node] > 2:
                    return False

        if value == 1:
            cycle = join(a, b, weight)

            if cycle == -1:
                return False
            
            if cycle == 1:
                solved = True

        queue.extend((a, b))

        return True

    def propagate(queue):
        queued = set(queue)
        queue = deque(queue)

        while queue and not solved:
            node = queue.popleft()
            queued.discard(node)
            needed = 2 - selected_count[node]
            available = unknown_count[node]

            if needed < 0 or needed > available:
                return False

            if needed == 0 or needed == available:
                value = 1 if needed else -1

                for edge_id in incident[node]:
                    if state[edge_id] == 0:
                        if not assign(edge_id, value, queue):
                            return False
                        
                        for endpoint in edges[edge_id][:2]:
                            if endpoint not in queued:
                                queued.add(endpoint)
        return True

    initial_queue = []
    for edge_id in forced_edges:
        assign(edge_id, 1, initial_queue)

        if solved:
            break

    frames = []

    while not solved:
        choices = None

        for node in range(len(dots)):
            needed = 2 - selected_count[node]

            if needed <= 0 or needed >= unknown_count[node]:
                continue

            undecided = [edge_id for edge_id in incident[node] if state[edge_id] == 0]
            node_choices = list(combinations(undecided, needed))

            if choices is None or len(node_choices) < len(choices[0]):
                choices = (node_choices, undecided)

                if len(node_choices) == 2:
                    break

        if choices is None:
            break

        node_choices, undecided = choices
        frames.append((node_choices, undecided, 0, len(edge_trail), len(dsu_trail)))
        advanced = False

        while frames and not advanced:
            node_choices, undecided, next_choice, edge_mark, dsu_mark = frames[-1]
            rollback(edge_mark, dsu_mark)

            if next_choice >= len(node_choices):
                frames.pop()
                continue

            frames[-1] = (node_choices, undecided, next_choice + 1, edge_mark, dsu_mark)
            chosen = set(node_choices[next_choice])
            queue = []
            valid = True

            for edge_id in undecided:
                value = 1 if edge_id in chosen else -1

                if not assign(edge_id, value, queue):
                    valid = False
                    break

                if solved:
                    break

            if valid and not solved:
                valid = propagate(queue)

            advanced = valid or solved

    solution_ports = [[] for _ in dots]

    for edge_id, (a, b, _, neighbor_a, neighbor_b) in enumerate(edges):
        if state[edge_id] != 1:
            continue

        for node, neighbor in ((a, neighbor_a), (b, neighbor_b)):
            i, j = dots[node]
            di, dj = neighbor[0] - i, neighbor[1] - j
            solution_ports[node].append((di, dj))

    for node, directions in enumerate(solution_ports):
        i, j = dots[node]
        tile = PORTS_PIPE.get(frozenset(directions))
        data[i][j] = tile
        G[dots[node]] = tile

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
    print('Part 2:', part_2(data, G, h, w))


if __name__ == '__main__':
    main()