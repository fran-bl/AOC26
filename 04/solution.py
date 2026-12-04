from itertools import chain


def check(mask, s):
    m_l = len(mask)
    idx = m_l

    while True:
        sub = s[idx:idx + m_l]

        for i in range(m_l):
            if i >= len(sub):
                return True
            
            if mask[i] == '?' and sub[i] != '?':
                mask[i] = sub[i]
            elif sub[i] != '?' and mask[i] != sub[i]:
                return False

        idx += m_l


def part_1(data):
    cnt = 0

    for s in data:
        s_l = len(s)
        unique = len(set(s) - {'?'})

        for l in range(unique, s_l + 1):
            if unique in [0, 1]:
                cnt += 1
                break

            mask = s[:l]

            if check(mask, s):
                cnt += len(mask)
                break

    return cnt


def part_2(data):
    return part_1([list(chain(*data))])


def main():
    with open('in.txt', 'r') as file:
        data = [list(line.strip()) for line in file.readlines()]

    print('Part 1:', part_1(data))
    print('Part 2:', part_2(data))


if __name__ == '__main__':
    main()