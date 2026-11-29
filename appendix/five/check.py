"""Validate the 22-vertex Ramsey axioms and replay a positive-hint LRAT proof.

A positive edge variable means blue. A depth variable records a LOWER
bound on the linear red nesting depth of an arc with a specified opening.
No solver or external Python modules are used.
"""
from collections import Counter
from dataclasses import dataclass
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent


def require(test, message):
    if not test:
        raise ValueError(message)


@dataclass(frozen=True)
class Arc:
    start: int
    size: int
    depth: int


class Instance:
    def __init__(self, order, path_order, nest_size=6):
        self.nest_size = nest_size
        self.n = order
        self.b = path_order
        self.edges = dict(enumerate(combinations(range(order), 2), 1))
        self.arcs = {}
        for start in range(order):
            for size in range(2, order + 1):
                for depth in range(1, min(self.nest_size - 1, size // 2) + 1):
                    index = len(self.edges) + len(self.arcs) + 1
                    self.arcs[index] = Arc(start, size, depth)

    def path(self, edges):
        vertices = sorted({v for e in edges for v in e})
        if len(vertices) != self.b or len(edges) != self.b - 1:
            return False
        perimeter = {tuple(sorted((v, vertices[j-1]))) for j, v in enumerate(vertices)}
        return set(edges) <= perimeter

    def contains(self, host, guest):
        return (guest.start - host.start) % self.n + guest.size <= host.size

    def disjoint(self, a, b):
        return ((a.start-b.start) % self.n >= b.size and
                (b.start-a.start) % self.n >= a.size)

    def licensed(self, clause):
        edges = [self.edges[abs(x)] for x in clause if abs(x) in self.edges]
        negative_edges = sum(x < 0 and -x in self.edges for x in clause)
        lower = [self.arcs[-x] for x in clause if -x in self.arcs]
        result = [self.arcs[x] for x in clause if x in self.arcs]

        if negative_edges:
            if negative_edges == len(clause) and self.path(edges):
                return 'blue paths'
        elif not edges:
            if len(lower) == len(result) == 1:
                src, dst = lower[0], result[0]
                if self.contains(dst, src) and src.depth >= dst.depth:
                    return 'depth inclusions'
            if len(lower) == 2 and not result:
                a, b = lower
                if self.disjoint(a, b) and a.depth + b.depth >= self.nest_size:
                    return 'separate nests'
        elif len(edges) == 1 and len(lower) <= 1 and len(result) <= 1:
            # If this edge is red, it surrounds any linear nest on
            # the indicated interior arc. Ascertain geometry directly.
            a, b = edges[0]
            obtained = 1 + (lower[0].depth if lower else 0)
            needed = result[0].depth if result else self.nest_size
            if obtained >= needed:
                for x, y in ((a,b), (b,a)):
                    steps = (y - x) % self.n
                    outer = Arc(x, steps + 1, obtained)
                    inner = Arc((x + 1) % self.n, steps - 1, obtained - 1)
                    if lower and not self.contains(inner, lower[0]):
                        continue
                    if result and not self.contains(result[0], outer):
                        continue
                    return 'enclosing red chords'
        raise ValueError(f'no graph-theoretic rule licenses {clause}')


def check(formula, proof, graph):
    with formula.open() as stream:
        header = stream.readline().split()
        require(len(header) == 4 and header[:2] == ['p','cnf'], 'bad DIMACS header')
        variables, expected = map(int, header[2:])
        require(variables == len(graph.edges) + len(graph.arcs), 'wrong variable table')
        database = {}
        counts = Counter()
        for i, line in enumerate(stream, 1):
            row = tuple(map(int, line.split()))
            require(row and row[-1] == 0, f'unterminated input {i}')
            clause = row[:-1]
            require(all(1 <= abs(x) <= variables for x in clause) and
                    len({abs(x) for x in clause}) == len(clause), f'invalid input {i}')
            counts[graph.licensed(clause)] += 1
            database[i] = clause
        require(len(database) == expected, 'incorrect input count')

    last = expected
    steps = 0
    with proof.open() as stream:
        for line in stream:
            row = list(map(int, line.split()))
            require(row and row.count(0) == 2 and row[-1] == 0, 'invalid proof record')
            split = row.index(0)
            identifier, clause, hints = row[0], row[1:split], row[split+1:-1]
            require(identifier > last and hints, f'invalid addition {identifier}')
            require(all(1 <= abs(x) <= variables for x in clause) and
                    len({abs(x) for x in clause}) == len(clause), f'bad clause at {identifier}')
            truths = {-x for x in clause}
            for j, reference in enumerate(hints):
                require(reference in database, f'unknown clause {reference}')
                premise = database[reference]
                require(not any(x in truths for x in premise), f'satisfied hint at {identifier}')
                free = [x for x in premise if -x not in truths]
                if j == len(hints) - 1:
                    require(not free, f'missing contradiction at {identifier}')
                else:
                    require(len(free) == 1, f'nonunit hint at {identifier}')
                    truths.add(free[0])
            database[identifier] = tuple(clause)
            last = identifier
            steps += 1
    require(steps and database[last] == (), 'empty clause missing')
    print(f'{expected} verified graph clauses, {steps} verified RUP additions, empty clause {last}')
    for family, count in sorted(counts.items()):
        print(f'{count:5}  {family}')


if __name__ == '__main__':
    check(HERE / 'unconditional.cnf', HERE / 'unconditional.lrat', Instance(22, 5))
