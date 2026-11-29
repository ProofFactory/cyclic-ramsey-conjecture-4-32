"""Check the antichain and local separation statements on explicit ordered graphs."""
from itertools import combinations, product


def require(condition, context):
    if not condition:
        raise ValueError(context)


def test_poset(n, edges):
    # Upward closures of comparabilities in the linear extension 0,...,n-1.
    reach = [0] * n
    for left in reversed(range(n)):
        for right in range(left + 1, n):
            if (left, right) in edges:
                reach[left] |= (1 << right) | reach[right]
    antichains = []
    for subset in range(1 << n):
        if all(not (subset >> i & 1 and reach[i] & subset) for i in range(n)):
            antichains.append(subset)
    width = max(x.bit_count() for x in antichains)
    full = [x for x in antichains if x.bit_count() == width]
    # Directly compare the two sides of the elementary transversal assertion.
    two_hit = any(all(x & ((1 << i) | (1 << j)) for x in full)
                  for i in range(n) for j in range(i, n))
    three_disjoint = any(not (x & y or x & z or y & z)
                         for x, y, z in combinations(full, 3))
    require(two_hit != three_disjoint, (n, edges))
    return width, len(full), two_hit


def interval_depth(word):
    n = len(word)
    depth = [[0] * (n + 1) for _ in range(n + 1)]
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length
            best = max(depth[i+1][j], depth[i][j-1])
            if word[i] >= word[j-1]:
                best = max(best, 1 + depth[i+1][j-1])
            depth[i][j] = best
    return depth[0][n]


def check_examples():
    for m in range(2, 13):
        d = 2*m - 1
        word = [1] * (d-1) + [2, 1] + [2] * (d-1)
        ending = []
        for i, letter in enumerate(word):
            ending.append(1 + max((ending[j] for j in range(i) if word[j] < letter), default=0))
        require(ending == word and all(word.count(x) == d for x in (1, 2)), (m, word))
        require(word.index(2) < len(word)-1-word[::-1].index(1), m)
        require(interval_depth(word) == m-1, m)
        if m <= 3:
            edges = {(i,j) for i,j in combinations(range(2*d),2) if word[i] < word[j]}
            require(test_poset(2*d, edges) == (d,2,True), m)


if __name__ == "__main__":
    count = 0
    for n in range(1, 6):
        pairs = list(combinations(range(n), 2))
        for bits in product((0,1), repeat=len(pairs)):
            test_poset(n, {pair for pair, bit in zip(pairs, bits) if bit})
            count += 1
    check_examples()
    print(f"Full-antichain transversal duality checked on {count} ordered graph inputs.")
    print("Two interleaved full ranks checked at m=2 through 12.")
