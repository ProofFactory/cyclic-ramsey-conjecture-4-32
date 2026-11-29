"""Small deterministic checks of the selected-witness argument."""
from itertools import combinations, product


def check_selection():
    count = 0
    for n_ends, n_starts in product(range(1, 7), repeat=2):
        order = range(n_ends + n_starts)
        for chosen in combinations(order, n_ends):
            ends = chosen
            starts = sorted(set(order).difference(ends))
            for u, v in product(range(1, n_starts + 1), range(1, n_ends + 1)):
                if starts[u - 1] < ends[-v]:
                    continue
                for j in range(1 + min(n_ends - v, n_starts - u)):
                    inner = [(ends[k + 1], starts[u + j - 2 - k]) for k in range(j)]
                    pairs = [(ends[0], starts[-1]), *inner]
                    assert all(x < y for x, y in pairs)
                    assert all(x < a < b < y for (x, y), (a, b) in zip(pairs, pairs[1:]))
                    count += 1
    return count


def check_parameters():
    count = 0
    for m in range(3, 101):
        first_odd = 2 * ((5*m + 3)//3) - 1
        for b in range(2*m + 2, 5*m + 1):
            if b % 2 and b < first_odd:
                continue
            F = (b + 1)//2
            t = F + m - 2
            order = ((2*m - 1)*(b - 1) + 1)//2
            A = order - (2*m - 2)*(F - 1) - 2
            h = min(m, 2 + (F - m + 1)//2)
            near = 1 + (2*F - t - 1)//2
            far = 1 + (2*F - b)//2
            assert F >= m + 1 and 2*F - 1 > t
            assert near > 0 and near + far >= h
            assert A == (F - 3 if b % 2 else F + m - 3)
            assert A >= 2*m - h
            count += 1
    return count


def check_old_gap():
    for m in range(8, 101):
        F = 3*m - 6
        # Number P_i and Q_i as i and F+i for 1<=i<=F.
        base = [(1, 2*F), *[(F-i, F+i+1) for i in reversed(range(m-2))]]
        inner = (F-m+2, F+m-1)
        outer = (2, 2*F-1)
        for added in (inner, outer):
            pairs = sorted([*base, added])
            assert len(pairs) == m and all(x < y for x, y in pairs)
            assert all(x < a < b < y for (x, y), (a, b) in zip(pairs, pairs[1:]))


if __name__ == '__main__':
    print(f"Verified {check_selection()} failed-separation choices and nested insertions.")
    print(f"Verified {check_parameters()} parity parameters for 3 <= m <= 100.")
    check_old_gap()
    print("Verified both additional chords for 8 <= m <= 100.")
