"""Independent input validator and positive-hint LRAT replay for NM12 vs MP8.

Run with Python 3 from any directory. See input-audit.md for the geometric
proof of each accepted clause family. No solver or project modules are used.
"""

from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys


ORDER = 37
BLUE_TARGET = 8
HALF_MATCHING = 3
HERE = Path(__file__).resolve().parent


def require(test, message):
    if not test:
        raise ValueError(message)


@dataclass(frozen=True)
class Arc:
    start: int
    size: int

    def fits_linearly_in(self, host):
        offset = (self.start - host.start) % ORDER
        return offset + self.size <= host.size

    def disjoint_from(self, other):
        return ((other.start - self.start) % ORDER >= self.size and
                (self.start - other.start) % ORDER >= other.size)


@dataclass(frozen=True)
class Threshold:
    kind: str
    arc: Arc
    level: int


def meanings():
    variables = {}
    for kind in ('D', 'P'):
        for start in range(ORDER):
            for size in range(1, ORDER + 1):
                maximum = min(5, size // 2) if kind == 'D' else min(7, size)
                for level in range(1, maximum + 1):
                    variables[len(variables) + 2] = Threshold(kind, Arc(start, size), level)
    return variables


def strictly_separated(height, width):
    """Audit each of the three individual mirror pairs in a local/wrap split."""
    length = height - width + 1
    if length < HALF_MATCHING or 2 * length - 1 <= height:
        return False
    for wrap in range(HALF_MATCHING + 1):
        local = HALF_MATCHING - wrap
        if (all(2 * length - 2 * j > height for j in range(local)) and
                all(2 * length - 2 * j >= BLUE_TARGET for j in range(wrap))):
            return True
    return False


@lru_cache(None)
def rank_counts(size, height):
    """Every possible population of the strictly separated highest levels.

    Levels are listed from highest down. Each has at most five vertices and
    at most two have size five. Enumerate just the chosen prefix; a tail of
    k levels with at most f full levels can attain all totals k..4k+min(k,f).
    """
    width = max((w for w in range(1, height + 1)
                 if strictly_separated(height, w)), default=0)
    remaining = height - width
    choices = []
    for counts in product(range(1, 6), repeat=width):
        available_full = 2 - counts.count(5)
        rest = size - sum(counts)
        if available_full >= 0 and remaining <= rest <= 4 * remaining + min(remaining, available_full):
            choices.append(counts)
    # Every joining test is coordinatewise increasing in the counts.
    # Checking only undominated possible vectors preserves the universal test.
    return tuple(counts for counts in choices if not any(
        other != counts and all(x <= y for x, y in zip(other, counts)) for other in choices))


def retains_clique(counts, removed, size):
    """Removing 'removed' vertices leaves a rank clique of at least 'size'."""
    return sum(max(0, c - size + 1) for c in counts) > removed


def proves_join(p, left, s, right):
    for a in range(1, len(left) + 1):
        for c in range(1, len(right) + 1):
            if (p - a + 1) + (s - c + 1) < BLUE_TARGET:
                continue
            x, y = left[:a], right[:c]
            for h in range(1, 1 + min(sum(x), sum(y), HALF_MATCHING)):
                needed = 2 * (HALF_MATCHING - h)
                if (needed == 0 or retains_clique(x, h, needed)
                        or retains_clique(y, h, needed)):
                    return True
    return False


@lru_cache(None)
def every_join(left_size, p, right_size, s):
    return all(proves_join(p, left, s, right)
               for left in rank_counts(left_size, p)
               for right in rank_counts(right_size, s))


def classify(clause, variables):
    positive = [variables[x] for x in clause if x > 0]
    negative = [variables[-x] for x in clause if x < 0]

    if len(positive) == len(negative) == 1:
        a, b = negative[0], positive[0]
        if a.kind == b.kind:
            if a.arc == b.arc and a.level >= b.level:
                return f'{a.kind} threshold monotonicity'
            if a.arc.fits_linearly_in(b.arc) and a.level >= b.level:
                return f'{a.kind} interval inclusion'
            if b.arc.fits_linearly_in(a.arc) and a.level - (a.arc.size - b.arc.size) >= b.level:
                return f'{a.kind} endpoint deletion'
    if len(positive) == 2 and not negative:
        a, b = sorted(positive, key=lambda t: t.kind)
        if a.kind == 'D' and b.kind == 'P' and a.arc == b.arc:
            depth, height = a.level - 1, b.level - 1
            if a.arc.size > (2 * depth + 1) * height:
                return 'rank-clique capacity'
            if depth <= 2 and a.arc.size > 4 * height + min(height, 2):
                return 'two-full-level capacity'
    if len(negative) == 2 and not positive and all(t.kind == 'D' for t in negative):
        a, b = negative
        if a.arc.disjoint_from(b.arc) and a.level + b.level >= 6:
            return 'disjoint linear red nests'
    require(len(negative) == 2 and all(t.kind == 'P' for t in negative),
            'unknown clause structure')
    a, b = negative
    require(a.arc.disjoint_from(b.arc), 'paths use intersecting intervals')
    expected_upper = {Threshold('P', t.arc, t.level + 1) for t in negative
                      if t.level < min(7, t.arc.size)}
    require({t for t in positive if t.kind == 'P'} == expected_upper, 'missing exact-height condition')
    guards = {t for t in positive if t.kind == 'D'}
    if not guards:
        require(min(a.level, b.level) >= 6 and a.level + b.level - 4 >= 8,
                'opposite path stacks insufficient')
        return 'opposite longest-path stacks'
    require(guards == {Threshold('D', a.arc, 3), Threshold('D', b.arc, 3)}, 'missing depth guard')
    require(every_join(a.arc.size, a.level, b.arc.size, b.level)
            and every_join(b.arc.size, b.level, a.arc.size, a.level),
            f'no universal reverse-band joining witness for {a}, {b}')
    return 'strictly separated rank-band joins'


def input_formula(path):
    database = {}
    counts = Counter()
    variables = meanings()
    maximum = None
    for line_number, line in enumerate(path.read_text().splitlines(), 1):
        tokens = line.split()
        if not tokens or tokens[0] == 'c':
            continue
        if maximum is None:
            require(len(tokens) == 4 and tokens[:2] == ['p', 'cnf'], 'invalid CNF header')
            maximum, expected = map(int, tokens[2:])
            continue
        literals = tuple(map(int, tokens))
        require(literals and literals[-1] == 0, f'unterminated CNF line {line_number}')
        clause = literals[:-1]
        require(all(abs(x) in variables and abs(x) <= maximum for x in clause), 'unknown input literal')
        require(len({abs(x) for x in clause}) == len(clause), 'repeated input variable')
        try:
            family = classify(clause, variables)
        except ValueError as err:
            raise ValueError(f'CNF line {line_number}, {clause}: {err}') from err
        counts[family] += 1
        database[len(database) + 1] = clause
    require(maximum is not None and len(database) == expected, 'inconsistent CNF header')
    return database, maximum, counts


def replay(path, database, maximum):
    before = len(database)
    last = before
    steps = 0
    for line_number, line in enumerate(path.read_text().splitlines(), 1):
        tokens = line.split()
        if not tokens or tokens[0] == 'c':
            continue
        entry = tuple(map(int, tokens))
        require(entry.count(0) == 2 and entry[-1] == 0, f'malformed LRAT line {line_number}')
        stop = entry.index(0)
        identifier, clause, hints = entry[0], entry[1:stop], entry[stop + 1:-1]
        require(identifier > last and hints, f'bad identifier or missing hints at {identifier}')
        require(all(0 < abs(x) <= maximum for x in clause), f'unknown proof variable at {identifier}')
        require(len({abs(x) for x in clause}) == len(clause), f'repeated proof variable at {identifier}')
        assigned = {-lit for lit in clause}  # signed literals currently true
        for index, hint in enumerate(hints):
            require(0 < hint < identifier and hint in database, f'invalid proof reference {hint}')
            source = database[hint]
            require(not any(lit in assigned for lit in source), f'satisfied hint {hint} at {identifier}')
            free = [lit for lit in source if -lit not in assigned]
            if index + 1 == len(hints):
                require(not free, f'last hint {hint} is not contradictory at {identifier}')
            else:
                require(len(free) == 1, f'non-unit hint {hint} at {identifier}')
                assigned.add(free[0])
        database[identifier] = clause
        last = identifier
        steps += 1
    require(last > before and database[last] == (), 'proof did not finish with the empty clause')
    return steps, last


def main():
    if len(sys.argv) not in (1, 3):
        raise SystemExit('usage: python3 check.py [formula.cnf proof.lrat]')
    cnf, proof = (map(Path, sys.argv[1:]) if len(sys.argv) == 3
                  else (HERE / 'tiny.cnf', HERE / 'tiny.lrat'))
    database, maximum, counts = input_formula(cnf)
    print(f'{len(database)} mathematically validated input clauses')
    for family, count in sorted(counts.items()):
        print(f'{count:5}  {family}')
    steps, final = replay(proof, database, maximum)
    print(f'{steps} ordered RUP additions verified; empty clause {final}')


if __name__ == '__main__':
    main()
