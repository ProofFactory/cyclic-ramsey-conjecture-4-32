#!/usr/bin/env python3
"""Small, self-contained checks for the cyclic Ramsey manuscript."""

from collections import Counter
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path


DATA = Path(__file__).resolve().parent / "data"
CNF = "nm8_mp4_n11.cnf"
LRAT = "nm8_mp4_n11.lrat"
HASHES = {
    CNF: "5a7a7fa14c5c64e7d4d2bf9e890f6d6ab3f30e27c3eb60127114411a5300c197",
    LRAT: "fbb9d23f92c8ccd9449c2273485a6b7d393de81dd26469a1999e0ea7d244f92f",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def cyclic_nest(edges):
    """Recognize a cyclic nest from its actual endpoint order."""
    if not edges:
        return True
    labels = sorted((vertex, i) for i, edge in enumerate(edges) for vertex in edge)
    if len({v for v, _ in labels}) != len(labels):
        return False
    order = [i for _, i in labels]
    for cut in range(len(order)):
        rotate = order[cut:] + order[:cut]
        if rotate == rotate[::-1]:
            return True
    return False


def check_word(word, q):
    n = len(word)
    cuts = [0] * (q + 1) + [n]
    while True:
        previous = cuts[:]
        for rank in range(1, q + 1):
            left, right = cuts[rank - 1], cuts[rank + 1]
            for t in range(left, right + 1):
                before = sum(a >= rank for a in word[left:t])
                after = sum(a <= rank for a in word[t:right])
                if before >= after:
                    cuts[rank] = t
                    break
        require(all(a <= b for a, b in zip(previous, cuts)), "decreasing update")
        if previous == cuts:
            break

    groups, used = [], []
    for rank in range(1, q + 1):
        left = [j for j in range(cuts[rank - 1], cuts[rank]) if word[j] >= rank]
        right = [j for j in range(cuts[rank], cuts[rank + 1]) if word[j] <= rank]
        require(len(left) - len(right) in (0, 1), "unbalanced group")
        groups.append(list(zip(left, reversed(right))))
        used.extend(left + right)
    require(sorted(used) == list(range(n)), "incomplete partition")

    total, largest = 0, 0
    for i, group in enumerate(groups):
        nest = group + groups[(i + q // 2) % q]
        require(all(u < v and word[u] >= word[v] for u, v in nest), "blue chord")
        require(cyclic_nest(nest), "bad partner nest")
        total += len(nest)
        largest = max(largest, len(nest))
    require(total >= n - q and q * (largest + 1) >= n, "rank-word inequality")


def balanced_tests():
    count = 0
    for q, limit in ((4, 6), (5, 4), (6, 3)):
        for n in range(limit + 1):
            for word in product(range(1, q + 1), repeat=n):
                check_word(word, q)
                count += 1
    for q in (4, 5, 8, 9):
        n = 4 * q + 1
        words = ([1] * n, [q] * n, [1 + j * q // n for j in range(n)],
                 [1 + (j * j + 7 * j + 3) % q for j in range(n)])
        for word in words:
            check_word(word, q)
            count += 1
    print(f"Balanced ranks verified on {count} words.")


def edge_ids(n):
    return {pair: i for i, pair in enumerate(combinations(range(n), 2))}


def pair(a, b):
    return min(a, b), max(a, b)


def forbidden_paths(n, ids):
    for a, b, c, d in combinations(range(n), 4):
        perimeter = [1 << ids[pair(u, v)] for u, v in ((a,b), (b,c), (c,d), (d,a))]
        for skip in perimeter:
            yield sum(perimeter) - skip


def check_neighborhoods(n, ids, blue):
    neighbors = [set() for _ in range(n)]
    for (u, v), i in ids.items():
        if blue & (1 << i):
            neighbors[u].add(v)
            neighbors[v].add(u)
    def is_red(u, v):
        return v not in neighbors[u]

    def select_clique(candidates, minimum):
        vertices = sorted(candidates)
        for choice in combinations(vertices, minimum):
            if all(is_red(u, v) for u, v in combinations(choice, 2)):
                return choice
        raise ValueError("designated red clique missing")

    proof_depth = 0
    for axis in range(n):
        red = [e for e in ids if sum(e) % n == axis and is_red(*e)]
        require(cyclic_nest(red), "endpoint-sum class")
        proof_depth = max(proof_depth, len(red))

    for v in range(n):
        if not neighbors[v]:
            continue
        offsets = sorted((u - v) % n for u in neighbors[v])
        arc = {(v + j) % n for j in range(offsets[0], offsets[-1] + 1)}
        for w in neighbors[v]:
            first = select_clique(neighbors[v] & arc, len(neighbors[v]) - 1)
            second = select_clique(neighbors[w] - arc, len(neighbors[w]) - 1)
            nest = []
            for vertices, origin in ((first, v + offsets[0]), (second, v + offsets[-1] + 1)):
                ordered = sorted(vertices, key=lambda x: (x - origin) % n)
                nest.extend(zip(ordered[:len(ordered) // 2], reversed(ordered)))
            require(cyclic_nest(nest) and all(is_red(*e) for e in nest), "clique pairing")
            proof_depth = max(proof_depth, len(nest))
    if n % 3 == 1:
        require(proof_depth >= (n - 1) // 3, "four-vertex path upper bound")


def neighborhood_tests():
    count = 0
    for n in range(2, 7):
        ids = edge_ids(n)
        forbidden = list(forbidden_paths(n, ids))
        for blue in range(1 << len(ids)):
            if any(blue & path == path for path in forbidden):
                continue
            check_neighborhoods(n, ids, blue)
            count += 1
    for n in (10, 16):
        ids = edge_ids(n)
        forbidden = list(forbidden_paths(n, ids))
        for seed in range(8):
            blue = 0
            for i in sorted(ids.values(), key=lambda j: ((j + 17 * seed) ** 3 % 65537, j)):
                trial = blue | (1 << i)
                if all(trial & path != path for path in forbidden):
                    blue = trial
            check_neighborhoods(n, ids, blue)
            count += 1
    print(f"Four-vertex path and separated-neighborhood checks passed on {count} graphs.")


def nest_masks(n, k, ids):
    for support in combinations(range(n), 2 * k):
        for cut in range(k):
            order = support[cut:] + support[:cut]
            yield sum(1 << ids[pair(order[j], order[-1-j])] for j in range(k))


def peeling_tests():
    count = 0
    for n in (6, 8):
        ids = edge_ids(n)
        masks = {k: tuple(nest_masks(n, k, ids)) for k in range(1, n // 2 + 2)}
        sides = []
        for u, v in ids:
            inside = set(range(u + 1, v))
            outside = set(range(n)) - inside - {u, v}
            sides.append(tuple(sum(1 << ids[e] for e in combinations(sorted(arc), 2))
                               for arc in (inside, outside)))
        if n == 6:
            graphs = range(1 << len(ids))
        else:
            full = (1 << len(ids)) - 1
            graphs = [0, full, *masks[3], *masks[4], *(full ^ s for s in masks[4])]
            for seed in range(32):
                graphs.append(sum(1 << j for j in ids.values()
                                  if ((j + 17 * seed) ** 3 % 101) < 47))
        for red in graphs:
            core = sum(1 << j for j, (left, right) in enumerate(sides)
                       if red & (1 << j) and red & left and red & right)
            for k in range(3, n // 2 + 2):
                original = any(red & s == s for s in masks[k])
                peeled = any(core & s == s for s in masks[k - 2])
                require(original == peeled, "peeling equivalence")
            count += 1
    print(f"Peeling equivalence checked on {count} graph inputs.")


def expected_clauses():
    ids = {e: i + 1 for e, i in edge_ids(11).items()}
    expected = Counter()
    for vertices in combinations(range(11), 8):
        for axis in (1, 3, 5, 7):
            pairs = [(-ids[pair(vertices[i], vertices[(axis-i) % 8])])
                     for i in range(8) if i < (axis-i) % 8]
            expected[tuple(sorted(pairs))] += 1
    for vertices in combinations(range(11), 4):
        perimeter = [ids[pair(vertices[i], vertices[(i+1) % 4])] for i in range(4)]
        for missing in perimeter:
            expected[tuple(sorted(e for e in perimeter if e != missing))] += 1
    return expected


def data_lines(name):
    digest = sha256()
    with (DATA / name).open("rb") as stream:
        for line in stream:
            digest.update(line)
            yield line.decode("ascii").split()
    require(digest.hexdigest() == HASHES[name], f"SHA-256 mismatch for {name}")


def certificate():
    expected = expected_clauses()
    clauses = [()]  # DIMACS and LRAT clause IDs start at one.
    lines = data_lines(CNF)
    require(next(lines) == ["p", "cnf", "55", "1980"], "DIMACS header")
    for fields in lines:
        raw = tuple(map(int, fields))
        require(raw and raw[-1] == 0, "unterminated DIMACS clause")
        clause = raw[:-1]
        key = tuple(sorted(clause))
        require(expected[key] > 0, "unexpected DIMACS clause")
        expected[key] -= 1
        clauses.append(clause)
    require(len(clauses) == 1981 and not any(expected.values()), "missing forbidden pattern")

    additions, hints = 0, 0
    for fields in data_lines(LRAT):
        tokens = list(map(int, fields))
        i = tokens.index(0)
        require(tokens[0] == len(clauses) and tokens[-1] == 0, "LRAT syntax")
        require(additions == 0 or clauses[-1], "proof continues after the empty clause")
        clause, steps = tuple(tokens[1:i]), tokens[i+1:-1]
        require(steps and all(0 < j < len(clauses) for j in steps), "LRAT hint range")
        require(all(0 < abs(x) <= 55 for x in clause), "LRAT literal range")
        truth = {-x for x in clause}
        require(not any(-x in truth for x in truth), "tautological addition")
        for pos, referred in enumerate(steps):
            hint = clauses[referred]
            require(not any(x in truth for x in hint), "satisfied LRAT hint")
            free = {x for x in hint if -x not in truth}
            if pos + 1 == len(steps):
                require(not free, "no final contradiction")
            else:
                require(len(free) == 1, "non-unit LRAT hint")
                truth.update(free)
        clauses.append(clause)
        additions += 1
        hints += len(steps)
    require(clauses[-1] == () and len(clauses) == 2044, "missing final empty clause")
    print(f"NM8 versus MP4 verified: 1980 clauses, {additions} RUP additions, {hints} hints, empty clause 2043.")


if __name__ == "__main__":
    balanced_tests()
    neighborhood_tests()
    peeling_tests()
    certificate()
