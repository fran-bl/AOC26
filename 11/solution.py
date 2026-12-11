class Interval:
    def __init__(self, a, b, cnt):
        self.a = a
        self.b = b
        self.cnt = cnt

    def __add__(self, x):
        return Interval(self.a + x, self.b + x, self.cnt)

    def __neg__(self):
        return Interval(-self.b, -self.a, self.cnt)

    def split(self, x):
        return [Interval(self.a, min(x - 1, self.b), self.cnt), Interval(max(x, self.a), self.b, self.cnt)]

    def __contains__(self, x):
        return self.a <= x <= self.b

    def __lt__(self, other):
        return (self.a, self.b) < (other.a, other.b)

    def __repr__(self):
        return f'[{self.a}, {self.b}, {self.cnt}]'


def part_1(data):
    acc = 2026

    for inst in data:
        match inst.split():
            case 'acc', '=', 'acc', '+', d, 'if', 'acc', '<', c:
                acc += int(d) if acc < int(c) else 0
            case 'acc', '=', 'acc', '+', d, 'if', 'acc', '>', c:
                acc += int(d) if acc > int(c) else 0
            case 'acc', '=', d, '-', 'acc', 'if', 'acc', '<', c:
                acc = (int(d) - acc) if acc < int(c) else acc
            case 'acc', '=', d, '-', 'acc', 'if', 'acc', '>', c:
                acc = (int(d) - acc) if acc > int(c) else acc
            case 'acc', '=', 'acc', '+', d:
                acc += int(d)
            case 'acc', '=', d, '-', 'acc':
                acc = int(d) - acc

    return acc


def part_2(data):
    ints = [Interval(-float('inf'), float('inf'), 1)]

    for inst in data:
        t = []

        for i in ints:
            match inst.split():
                case 'acc', '=', 'acc', '+', d, 'if', 'acc', '<', c:
                    a, b = i.split(int(c))
                    t.extend([a + int(d), b])
                case 'acc', '=', 'acc', '+', d, 'if', 'acc', '>', c:
                    a, b = i.split(int(c) + 1)
                    t.extend([a, b + int(d)])
                case 'acc', '=', d, '-', 'acc', 'if', 'acc', '<', c:
                    a, b = i.split(int(c))
                    t.extend([-a + int(d), b])
                case 'acc', '=', d, '-', 'acc', 'if', 'acc', '>', c:
                    a, b = i.split(int(c) + 1)
                    t.extend([a, -b + int(d)])
                case 'acc', '=', 'acc', '+', d:
                    t.append(i + int(d))
                case 'acc', '=', d, '-', 'acc':
                    t.append(-i + int(d))

        counts = {}

        for i in t:
            if i.a <= i.b:
                counts[i.a] = counts.setdefault(i.a, 0) + i.cnt
                counts[i.b + 1] = counts.setdefault(i.b + 1, 0) - i.cnt

        new = []
        s = None
        count = 0

        for c, cnt in sorted(counts.items()):
            if count != 0:
                new.append(Interval(s, c - 1, count))

            s = c
            count += cnt

        ints = new

    return sum(i.cnt for i in ints if 2026 in i)


def main():
    with open('in.txt', 'r') as file:
        data = file.readlines()

    print('Part 1:', part_1(data))
    print('Part 2:', part_2(data))


if __name__ == '__main__':
    main()