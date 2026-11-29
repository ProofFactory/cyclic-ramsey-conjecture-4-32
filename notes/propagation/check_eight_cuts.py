"""Verify a moving-cut obstruction for m=3, b=8. Run with python3 -B."""
from collections import Counter
from functools import lru_cache
from check_two_stacks import residual

N = 37


def red_matrix():
    red = [[False] * N for _ in range(N)]
    for i in range(N):
        lengths = {1, 2}
        if i >= 16:
            lengths.add(3)
        if i == 1:
            lengths.add(4)
        if i == 10:
            lengths.add(17)
        if i != 28:
            lengths.add(18)
        for length in lengths:
            j = (i + length) % N
            red[i][j] = red[j][i] = True
    return red


def interval_profiles(red):
    nest = [[0] * N for _ in range(N + 1)]
    path = [[0] * N for _ in range(N + 1)]
    for length in range(2, N + 1):
        for first in range(N):
            second = (first + 1) % N
            last = (first + length - 1) % N
            nest[length][first] = max(
                nest[length - 1][first], nest[length - 1][second],
                nest[length - 2][second] + red[first][last])
    for first in range(N):
        ranks = []
        for length in range(1, N + 1):
            last = (first + length - 1) % N
            predecessors = (rank for j, rank in enumerate(ranks)
                            if not red[(first + j) % N][last])
            ranks.append(1 + max(predecessors, default=0))
            path[length][first] = max(path[length - 1][first], ranks[-1])
    return nest, path


def main():
    red = red_matrix()
    nest, path = interval_profiles(red)
    assert max(nest[N]) == 5 and set(path[N]) == {11}
    blue = list(range(0, 29, 4))
    assert len(blue) == 8 and all(not red[i][j] for i, j in zip(blue, blue[1:]))
    assert [i for i in range(N) if nest[18][i] >= 3] == [10]
    assert [i for i in range(N) if nest[19][i] < 3] == [1, 28]
    assert max(nest[17]) < 3 and min(nest[20]) >= 3
    allowed = lru_cache(None)(lambda a, b: set(residual(3, 8, a, b)))
    counts, short = Counter(), Counter()
    for total in range(34, 38):
        for a in range(1, total // 2 + 1):
            b = total - a
            for i in range(N):
                for gap in range(N - total + 1):
                    j = (i + a + gap) % N
                    if max(nest[a][i], nest[b][j]) >= 3:
                        continue
                    p, s = path[a][i], path[b][j]
                    if total >= 36:
                        assert (p, s) in allowed(a, b)
                        counts[a, b] += 1
                    elif min(a, b) >= 17 and max(p, s) <= 5:
                        # Direct bands of threshold four, independent of total.
                        short[a, b] += 1
    assert counts == {(17, 19): 4, (18, 18): 70, (18, 19): 1}
    assert short == {(17, 17): 60, (17, 18): 21}
    print("Maximum cyclic red nest 5; maximum blue path 11.")
    print("All 75 ordered placements of near-total light pairs pass.")
    print("Short low pairs: 60 of sizes (17,17), 21 of sizes (17,18).")


if __name__ == '__main__':
    main()
