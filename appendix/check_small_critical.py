"""Exhaust all critical edge colorings at b=3,4,5, using only Python 3."""
from collections import Counter
from itertools import combinations


def critical(m):
    n = 3*m
    pairs = list(combinations(range(n), 2))
    edge_bit = {pair: 1 << i for i, pair in enumerate(pairs)}

    def mask(edges):
        return sum(edge_bit[tuple(sorted(edge))] for edge in edges)

    # Each mask forbids assigning its indicated color to all of its edges.
    # NM6 has three distinct shifts on a fixed six-set; the other three repeat.
    red_patterns = {
        mask((vs[(i+j)%6], vs[(i+5-j)%6]) for j in range(3))
        for vs in combinations(range(n), 6) for i in range(3)
    }
    order = m+1
    blue_patterns = {
        mask((vs[(i+j)%order], vs[(i+j+1)%order]) for j in range(m))
        for vs in combinations(range(n), order) for i in range(order)
    }
    all_bits = (1 << len(pairs))-1
    counts = Counter()

    def simplify(patterns, own, opposite):
        """Delete broken patterns. A singleton residual forces the other color."""
        residual = []
        forced = 0
        for pattern in patterns:
            if pattern & opposite:
                continue
            rest = pattern & ~own
            if not rest:
                return None, 0
            if rest & (rest-1):
                residual.append(rest)
            else:
                forced |= rest
        return residual, forced

    def search(red, blue, red_patterns, blue_patterns):
        counts['nodes'] += 1
        while True:
            red_patterns, force_blue = simplify(red_patterns, red, blue)
            if red_patterns is None:
                return
            blue_patterns, force_red = simplify(blue_patterns, blue, red)
            if blue_patterns is None or force_red & force_blue:
                return
            if not (force_red | force_blue):
                break
            red |= force_red
            blue |= force_blue
        free = all_bits & ~(red | blue)
        if not free:
            yield red
            return
        clause = min(red_patterns+blue_patterns, key=int.bit_count, default=free)
        bit = clause & -clause
        yield from search(red|bit, blue, red_patterns, blue_patterns)
        yield from search(red, blue|bit, red_patterns, blue_patterns)

    # Starting from no assumptions covers all edge colorings.
    answers = set(search(0, 0, sorted(red_patterns), sorted(blue_patterns)))
    canonical = mask((x,y) for x,y in pairs if min(y-x,n-y+x) <= 2)
    expected = {canonical}
    if m == 2:
        for start in (0, 1):
            blue = mask(((start+j)%n, (start+j+1)%n) for j in range(0,n,2))
            expected.add(all_bits ^ blue)
    if answers != expected:
        raise ValueError(f"Unexpected solutions for b={m+1}: {answers ^ expected}")
    print(f"b={m+1} n={n} red_patterns={len(red_patterns)} "
          f"blue_patterns={len(blue_patterns)} nodes={counts['nodes']} "
          f"labeled_colorings={len(answers)}")


if __name__ == '__main__':
    for m in (2, 3, 4):
        critical(m)
