#!/usr/bin/env python3
"""Finite local checks of the exceptional join and the two-sided clique split."""

from itertools import combinations, permutations, product


def require(test, reason):
    if not test:
        raise ValueError(reason)


def interleavings(clique, high, base, extra):
    for positions in combinations(range(clique + high), high):
        word = [base] * (clique + high)
        for i in positions:
            word[i] = extra
        yield word


def ordered_depth(word):
    # A and B are the threshold cliques. X and Y are the higher bands.
    # Omit all intraband edges of X and Y, retaining only the guaranteed colors.
    red_pairs = {"AA", "BB", "AY", "XB", "XY"}
    n = len(word)
    previous = [0] * (n + 1)
    current = previous[:]
    for length in range(2, n + 1):
        following = []
        for i in range(n + 1 - length):
            j = i + length - 1
            red = (word[i] + word[j]) in red_pairs
            following.append(max(current[i], current[i + 1], previous[i + 1] + red))
        previous, current = current, following
    return current[0]


def exceptional_join():
    profiles, small_shapes = 0, set()
    for m in range(2, 8):
        r = 2 * m - 1
        for a, d in product(range(1, m + 1), repeat=2):
            # Positive rank classes, with fewer than m vertices above threshold.
            for x in ([0] if a == 1 else range(a - 1, m)):
                for y in ([0] if d == 1 else range(d - 1, m)):
                    for excess in range(max(0, a + d - 2)):
                        deficit = r * (excess + 1) - 1
                        remaining = deficit - (r * (a + d - 2) - x - y)
                        if remaining < 0:
                            continue
                        require(a + d == excess + 3 and remaining == x + y - 1,
                                "exceptional rank thresholds or remaining deficit")
                        for c, e in product(range(m - x, r + 1), range(m - y, r + 1)):
                            if (r - c) + (r - e) > remaining:
                                continue
                            profiles += 1
                            require(max(c + y, e + x) >= 2 * m, "join counting")
                            if m <= 3:
                                small_shapes.add((m, c, x, e, y))
    orders = 0
    for m, c, x, e, y in sorted(small_shapes):
        for first in interleavings(c, x, "A", "X"):
            for second in interleavings(e, y, "B", "Y"):
                require(ordered_depth(first + second) >= m, "ordered exceptional join")
                orders += 1
    return profiles, len(small_shapes), orders


def required_length(order, masks, prefix):
    # C occupies positions 0..3. The two path ends have names 4 and 5.
    # Name 6 denotes the exceptional endpoint, blue to none of C.
    def red(u, v):
        u, v = sorted((u, v))
        return v < 4 or u >= 4 or v == 6 or not (masks[v - 4] & (1 << u))

    for length in range(5):
        vertices = order + tuple(range(length)) if prefix else tuple(range(4 - length, 4)) + order
        if any(red(a, d) and red(b, c) for a, b, c, d in combinations(vertices, 4)):
            return length
    raise ValueError("the four-vertex C clique did not supply a nest")


def clique_split():
    # D1 and D2 are separate red triples. Their respective exceptional vertices
    # Y and Z receive the same local name 6; Y and Z are different vertices.
    # The two path pairs are identified by their common local label, 4 or 5.
    orders = tuple(permutations((4, 5, 6)))
    masks = tuple(product(range(16), repeat=2))
    prefix = [(m, required_length(o, m, True)) for o in orders for m in masks]
    suffix = [(m, required_length(o, m, False)) for o in orders for m in masks]
    red_splits = closures = 0
    for ends, left in prefix:
        # If the complementary suffix fails, omit the final vertex of this
        # first successful prefix, as in the proof. The two pieces are disjoint.
        left_mask = (1 << (left - 1)) - 1
        right_mask = 15 ^ ((1 << left) - 1)
        for starts, right in suffix:
            if left + right <= 4:
                red_splits += 1
            else:
                require(any(ends[i] & left_mask and starts[i] & right_mask for i in (0, 1)),
                        "no paired blue path crossing the two prescribed pieces")
                closures += 1
    # Count configurations that exclude every blue closure, regardless of cut.
    one_pair = sum(not any((end & (1 << i)) and (start & (1 << j))
                           for i in range(4) for j in range(i + 1, 4))
                   for start, end in product(range(16), repeat=2))
    return red_splits, closures, len(orders) ** 2 * one_pair ** 2


if __name__ == "__main__":
    profiles, shapes, orders = exceptional_join()
    print(f"Exceptional joins: {profiles} rank profiles for m=2..7.")
    print(f"Actual linear nesting: {orders} ordered configurations from {shapes} shapes for m=2,3.")
    splits, closures, path_free = clique_split()
    print(f"Two-sided split at m=2: {splits + closures} configurations, "
          f"{splits} with disjoint red nests, {closures} requiring a paired blue closure.")
    print(f"Of these, {path_free} configurations permit no paired blue closure at any cut.")
