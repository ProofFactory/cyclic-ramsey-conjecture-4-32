"""Audit the graph semantics, rotation coverage, LRAT refutation and lower witness."""
from itertools import combinations
from math import comb
from pathlib import Path
import argparse


def require(condition, message):
    if not condition:
        raise ValueError(message)


def cycle_shifts(vertices):
    for shift in range(len(vertices)):
        yield vertices[shift:] + vertices[:shift]


def edge(a, b):
    return (a, b) if a < b else (b, a)


def template_edges(vertices, matching):
    """Embed the literal cyclic template on a given sorted set of vertices."""
    for order in cycle_shifts(vertices):
        if matching:
            yield {edge(order[i], order[5-i]) for i in range(3)}
        else:
            yield {edge(a, b) for a, b in zip(order, order[1:])}


def check_input(path):
    n = 28
    edges = [None] + list(combinations(range(n), 2))
    with path.open() as stream:
        tag, kind, nv, nc = stream.readline().split()
        require((tag, kind) == ("p", "cnf"), "bad DIMACS header")
        variables = int(nv)
        records = [tuple(map(int, line.split())) for line in stream]
    require(len(records) == int(nc), "incorrect clause count")
    selectors = set(range(len(edges), variables + 1))
    links = {s: [] for s in selectors}
    covers = 0
    clauses = [None]
    pattern_counts = [0, 0]
    for row in records:
        require(row and row[-1] == 0, "missing clause terminator")
        clause = row[:-1]
        require(all(1 <= abs(lit) <= variables for lit in clause), "bad literal")
        require(len(set(clause)) == len(clause), "duplicate literal")
        clauses.append(clause)
        if set(clause) == selectors:
            covers += 1
        elif len(clause) == 2 and -clause[0] in selectors and 0 < clause[1] < len(edges):
            links[-clause[0]].append(edges[clause[1]])
        else:
            matching = len(clause) == 3 and all(lit < 0 for lit in clause)
            path_clause = len(clause) == 9 and all(lit > 0 for lit in clause)
            require(matching or path_clause, "unexpected input clause")
            require(all(abs(lit) < len(edges) for lit in clause), "expected edge literals")
            pairs = {edges[abs(lit)] for lit in clause}
            vertices = sorted({v for pair in pairs for v in pair})
            require(len(vertices) == (6 if matching else 10), "wrong template order")
            require(any(pairs == template for template in template_edges(vertices, matching)),
                    "clause is not a cyclic embedding of its target")
            pattern_counts[0 if matching else 1] += 1
    require(covers == 1, "missing or duplicate case disjunction")
    covered = set()
    for pairs in links.values():
        seed = {v for pair in pairs for v in pair}
        require(len(seed) == 4 and set(pairs) == set(combinations(sorted(seed), 2)),
                "selector does not specify a red clique on four vertices")
        orbit = {tuple(sorted((v + t) % n for v in seed)) for t in range(n)}
        require(covered.isdisjoint(orbit), "duplicate rotation class")
        covered.update(orbit)
    require(len(covered) == comb(n, 4), "missing rotation class")
    print(f"CNF semantics: {len(covered)} quartets in {len(links)} rotation classes; "
          f"{pattern_counts[0]} matching clauses and {pattern_counts[1]} path clauses.")
    return variables, clauses


def check_proof(path, variables, clauses):
    additions = 0
    with path.open() as stream:
        for line in stream:
            nums = list(map(int, line.split()))
            cut = nums.index(0)
            idx = nums[0]
            conclusion = tuple(nums[1:cut])
            hints = nums[cut+1:-1]
            require(idx == len(clauses) and cut >= 1 and nums[-1] == 0 and hints,
                    "malformed LRAT addition")
            require(all(0 < abs(lit) <= variables for lit in conclusion), "bad conclusion")
            true_literals = {-lit for lit in conclusion}
            require(all(-lit not in true_literals for lit in true_literals),
                    "tautological conclusion outside proof format")
            for k, hint in enumerate(hints):
                require(0 < hint < idx, "unavailable antecedent")
                premise = clauses[hint]
                require(all(lit not in true_literals for lit in premise), "satisfied hint")
                pending = [lit for lit in premise if -lit not in true_literals]
                if k + 1 == len(hints):
                    require(not pending, "final hint does not yield conflict")
                else:
                    require(len(pending) == 1, "non-unit propagation hint")
                    true_literals.add(pending[0])
            clauses.append(conclusion)
            additions += 1
    require(additions and clauses[-1] == (), "no derived empty clause")
    print(f"LRAT: {additions} checked RUP additions, ending in the empty clause.")


def check_lower():
    n = 27
    red = {pair for pair in combinations(range(n), 2)
           if min(pair[1] - pair[0], n - pair[1] + pair[0]) <= 2}
    for subset in combinations(range(n), 6):
        require(all(not pattern <= red for pattern in template_edges(subset, True)),
                "red nested matching in proposed lower witness")
    maximum = 0
    for order in cycle_shifts(list(range(n))):
        ranks = {}
        for v in order:
            ranks[v] = 1 + max((r for u, r in ranks.items() if edge(u, v) not in red),
                               default=0)
        maximum = max(maximum, max(ranks.values()))
    require(maximum == 9, "unexpected longest cyclic blue path")
    print(f"Lower witness: {len(red)} red edges, all {comb(n, 6)} six-sets checked, "
          f"maximum blue path order {maximum} over all {n} cuts.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", nargs="?", type=Path,
                        default=Path(__file__).resolve().parent)
    directory = parser.parse_args().directory
    variables, clauses = check_input(directory / "upper.cnf")
    check_proof(directory / "upper.lrat", variables, clauses)
    check_lower()
