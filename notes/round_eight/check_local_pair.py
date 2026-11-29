"""Check a two-interval obstruction to gluing with compulsory red edges only."""
from itertools import combinations


WORDS = [('111212122233334', '334332322212111'),
         ('112112223233343', '343332221221111')]


def require(test):
    if not test:
        raise ValueError('witness check failed')


def red(i, j):
    if i > j:
        return red(j, i)
    list_i, u = divmod(i, 15)
    list_j, v = divmod(j, 15)
    f, g = WORDS[list_i]
    if list_i == list_j:
        return f[u] >= f[v] or g[u] <= g[v]
    a, z = WORDS[list_j]
    return int(f[u]) + int(z[v]) >= 7 or int(a[v]) + int(g[u]) >= 7


def ranks(vertices):
    ranks_at = {}
    for p, v in enumerate(vertices):
        ranks_at[v] = 1 + max((ranks_at[u] for u in vertices[:p] if not red(u, v)), default=0)
    return ranks_at


def rotations(seq):
    return (seq[i:] + seq[:i] for i in range(len(seq)))


def cyclic_blue(seq):
    return max(max(ranks(order).values()) for order in rotations(seq))


def linear_red(seq):
    depth = {}
    for size in range(2, len(seq) + 1):
        for i in range(len(seq) - size + 1):
            j = i + size - 1
            depth[i, j] = max(depth.get((i+1, j), 0), depth.get((i, j-1), 0),
                              int(red(seq[i], seq[j])) + depth.get((i+1, j-1), 0))
    return depth[0, len(seq)-1]


def main():
    for which, (f, g) in enumerate(WORDS):
        seq = list(range(15*which, 15*(which+1)))
        ends, starts = ranks(seq), ranks(seq[::-1])
        require(''.join(str(ends[v]) for v in seq) == f)
        require(''.join(str(starts[v]) for v in seq) == g)
        linear, cyclic = linear_red(seq), cyclic_blue(seq)
        require(linear == 2 and cyclic < 7)
        # Here the within-list blue relation is transitive (both ranks
        # change strictly in opposite directions), so full antichains
        # are precisely the five-element red cliques.
        full = [tuple(S) for S in combinations(seq, 5)
                if all(red(x,y) for x,y in combinations(S, 2))]
        require(all(A[-1] >= B[0] for A in full for B in full))
        require(all(len(set(A + B + C)) < 15 for A,B,C in combinations(full, 3)))
        print(f'window {which+1}: linear red depth {linear}, cyclic blue height {cyclic}, '
              f'{len(full)} full antichains')
    seq = list(range(30))
    depth = max(linear_red(order) for order in rotations(seq))
    blue = cyclic_blue(seq)
    require(depth == 5 and blue >= 7)
    print(f'combined: cyclic red depth {depth}, cyclic blue height {blue}')


if __name__ == '__main__':
    main()
