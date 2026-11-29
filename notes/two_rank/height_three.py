"""Exact finite reduction for m=3, b=5, p=2, E=0 at the exceptional profile."""
from functools import lru_cache
from itertools import combinations, product


def pair(x, y):
    return tuple(sorted((x, y)))


def depth(vertices, red):
    """Linear red nesting depth in the specified physical order."""
    @lru_cache(None)
    def solve(i, j):
        if i >= j:
            return 0
        inner = solve(i + 1, j - 1) + (pair(vertices[i], vertices[j]) in red)
        return max(solve(i + 1, j), solve(i, j - 1), inner)

    return solve(0, len(vertices) - 1)


def rotations(n):
    for i in range(n):
        yield [(i + offset) % n for offset in range(n)]


def short_edges(starts, ends):
    return {(i, j) for i, j in combinations(range(10), 2)
            if (j < 9 and i not in starts) or (i > 0 and j not in ends)}


def join_edges(starts, ends, long_starts, long_ends):
    return (set(combinations(long_starts, 2)) | set(combinations(long_ends, 2))
            | set(product(starts, long_ends)) | set(product(ends, long_starts)))


def short_cases():
    survivors = []
    for early in combinations(range(4), 3):
        for late in combinations(range(6, 10), 3):
            starts = set(early) | {5}
            ends = set(late) | {4}
            red = short_edges(starts, ends) | join_edges(starts, ends, [10, 11], [12, 13])
            if max(depth(list(range(9)), red), depth(list(range(1, 10)), red)) >= 3:
                continue
            if all(depth(row, red) < 6 for row in rotations(14)):
                survivors.append((starts, ends))
    return survivors


def long_cases():
    edges = list(combinations(range(12), 2))
    # Direct test using every six-position subsequence, independent of depth().
    mirrors = [list(zip(row[:3], reversed(row[3:])))
               for row in combinations(range(12), 6)]

    def shallow(red):
        return not any(all(e in red for e in triple) for triple in mirrors)

    words = []
    total = 0
    for top in combinations(range(12), 2):
        remaining = [i for i in range(12) if i not in top]
        for low in combinations(remaining, 5):
            total += 1
            f = tuple(3 if i in top else 1 if i in low else 2 for i in range(12))
            if max(low) < min(i for i in remaining if i not in low):
                continue
            if shallow({(i, j) for i, j in edges if f[i] >= f[j]}):
                words.append(f)
    assert (total, len(words)) == (16632, 20)
    survivors = []
    for f, reversed_g in product(words, repeat=2):
        g = reversed_g[::-1]
        if any(a + b > 4 for a, b in zip(f, g)):
            continue
        red = {(i, j) for i, j in edges if f[i] >= f[j] or g[i] <= g[j]}
        if shallow(red):
            survivors.append((f, g, red))
    return survivors


def check():
    short = short_cases()
    assert short == [({0, 2, 3, 5}, {4, 6, 7, 9})]
    starts, ends = short[0]
    long = long_cases()
    assert len(long) == 1
    f, g, long_red = long[0]
    assert ''.join(map(str, f)) == '111121222233'
    assert ''.join(map(str, g)) == '332222121111'
    long_starts = [10+i for i, value in enumerate(g) if value == 3]
    long_ends = [10+i for i, value in enumerate(f) if value == 3]
    red = short_edges(starts, ends) | join_edges(starts, ends, long_starts, long_ends)
    red |= {(i+10, j+10) for i, j in long_red}

    path = (0, 1, 9, 14, 20)
    # Endpoint sequences in physical order, starting at outer left endpoint.
    nests = [(1, 2, 3, 4, 5, 6, 7, 8, 10, 20, 21, 0),
             (1, 2, 3, 5, 8, 9),
             (2, 3, 5, 9, 10, 11, 12, 13, 14, 20, 21, 1),
             (14, 16, 17, 18, 19, 20)]
    for x, y, nest in zip(path, path[1:], nests):
        if len(nest) == 12:
            distances = [(a - nest[0]) % 22 for a in nest]
            assert distances == sorted(set(distances))
        else:
            assert list(nest) == sorted(set(nest))
            assert set(nest) <= set(range(1, 10)) or set(nest) <= set(range(10, 22))
        half = len(nest)//2
        pairs = {pair(i, j) for i, j in zip(nest[:half], reversed(nest[half:]))}
        assert pairs - red == {pair(x, y)}
    print('Checked 16 short cases, 16,632 directional words and 400 word pairs.')
    print('The unique joint case forces the blue path 0, 1, 9, 14, 20.')


if __name__ == '__main__':
    check()
