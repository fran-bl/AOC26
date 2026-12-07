import re
import z3


def solve(solver, P):
    assert solver.check() == z3.sat
    m = solver.model()

    return ','.join(m[v].as_string() for v in P)


def main():
    with open('in.txt', 'r') as file:
        data = file.readlines()
        solver = z3.Solver()

        for line in data:
            P = lambda S: z3.Reals(f'{S}_x {S}_y')
            V = re.findall(r'[A-Z]+', line)
            loc = re.findall(r'[+-]*\d+', line)

            if len(V) == 1:
                solver.add(*(p == int(v) for p, v in zip(P(V[0]), loc)))
            elif len(V) == 2:
                solver.add(*(p == q + int(v) for p, q, v in zip(P(V[0]), P(V[1]), loc)))
            else:
                solver.add(*(2 * p == q + r for p, q, r in zip(P(V[0]), P(V[1]), P(V[2]))))

    print('Part 1:', solve(solver, P('SHOVEL')))
    print('Part 2:', solve(solver, P('X')))

    # note: i fuckin hate z3 days

if __name__ == '__main__':
    main()