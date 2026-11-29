"""Build a symmetry-reduced avoidance CNF and an LRAT refutation using only RUP."""
from itertools import combinations
from pathlib import Path
import argparse

N = 28
PAIRS = list(combinations(range(N), 2))
EDGE = {pair: i for i, pair in enumerate(PAIRS, 1)}


def representative(quartet):
    return min(tuple(sorted((v - origin) % N for v in quartet)) for origin in quartet)


def nested_clause(seed, x, y):
    """Find a separator and a red edge on each of its two open sides."""
    required = (x, y)
    for first, second in combinations(combinations(seed, 2), 2):
        triple = (first, second, required)
        if len(set(first + second + required)) != 6:
            continue
        for i, (a, b) in enumerate(triple):
            inside = [sum(a < v < b for v in edge)
                      for j, edge in enumerate(triple) if j != i]
            if sorted(inside) == [0, 2]:
                return tuple(sorted(-EDGE[edge] for edge in triple))
    raise ValueError("no nested matching supports the proposed blue edge")


def build(destination):
    seeds = sorted({representative(q) for q in combinations(range(N), 4)})
    selectors = list(range(len(EDGE) + 1, len(EDGE) + 1 + len(seeds)))
    clause_ids = {}

    def add(clause):
        return clause_ids.setdefault(tuple(clause), len(clause_ids) + 1)

    cover = add(selectors)
    hints_by_case = []
    for selector, seed in zip(selectors, seeds):
        hints = [add((-selector, EDGE[pair])) for pair in combinations(seed, 2)]
        # Gaps alternate between the two classes. Within a class every pair
        # can be certified by two disjoint edges of the assumed clique.
        classes = [[], []]
        for v in range(N):
            if v not in seed:
                classes[sum(u < v for u in seed) % 2].append(v)
        path = max(classes, key=len)[:10]
        steps = list(zip(path, path[1:]))
        hints.extend(add(nested_clause(seed, x, y)) for x, y in steps)
        hints.append(add(tuple(EDGE[pair] for pair in steps)))
        hints_by_case.append(hints)

    destination.mkdir(parents=True, exist_ok=True)
    with (destination / "upper.cnf").open("w") as output:
        print("p cnf", selectors[-1], len(clause_ids), file=output)
        for clause in clause_ids:
            print(*clause, 0, file=output)
    with (destination / "upper.lrat").open("w") as output:
        learned = []
        for selector, hints in zip(selectors, hints_by_case):
            idx = len(clause_ids) + len(learned) + 1
            print(idx, -selector, 0, *hints, 0, file=output)
            learned.append(idx)
        print(learned[-1] + 1, 0, *learned, cover, 0, file=output)
    print(f"{len(seeds)} rotation classes, {len(clause_ids)} input clauses, "
          f"{len(learned) + 1} LRAT additions")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    build(parser.parse_args().destination)
