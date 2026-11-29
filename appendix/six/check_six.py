"""Verify the 13-vertex ordered lemma from an ordered unit-propagation proof."""
from itertools import combinations
from pathlib import Path
import sys


def formula():
    vertices = range(13)
    red = {pair: i for i, pair in enumerate(combinations(vertices, 2), 1)}
    start = [79+i for i in vertices]
    end = [92+i for i in vertices]
    pivot = [105+i for i in vertices]
    clauses = []
    for v in combinations(vertices, 6):
        clauses.append(tuple(-red[v[i],v[5-i]] for i in range(3)))
    for a, b, c in combinations(vertices, 3):
        clauses.append((red[a,b], red[b,c], start[a]))
        clauses.append((red[a,b], red[b,c], end[c]))
    clauses.append(tuple(pivot))
    for i in vertices:
        for X, side in ((start,range(i)), (end,range(i+1,13))):
            for a, b, c in combinations(side, 3):
                clauses.append((-pivot[i],-X[a],-X[b],-X[c]))
    return clauses


def check(clauses, path):
    # One-indexed original and derived clause identifiers are preserved.
    db = {i: c for i, c in enumerate(clauses, 1)}
    last = len(db)
    count = 0
    with path.open('r', encoding='ascii') as file:
        for line in file:
            row = [int(x) for x in line.split()]
            if not row or row[-1] != 0:
                raise ValueError("malformed proof line")
            key = row[0]
            sep = row.index(0, 1)
            derived = row[1:sep]
            hints = row[sep+1:-1]
            if key <= last or not hints or any(abs(x)>117 for x in derived):
                raise ValueError("invalid proof identifier or literal")
            assumed = {-x for x in derived}
            if any(-x in assumed for x in assumed):
                raise ValueError("contradictory initial assignment")
            for index, hint in enumerate(hints):
                premise = db[hint]
                if any(x in assumed for x in premise):
                    raise ValueError("satisfied propagation premise")
                unknown = [x for x in premise if -x not in assumed]
                if not unknown:
                    if index != len(hints)-1:
                        raise ValueError("premature contradiction")
                elif len(unknown)==1 and index < len(hints)-1:
                    assumed.add(unknown[0])
                else:
                    raise ValueError("expected a unit premise or final contradiction")
            db[key] = derived
            last = key
            count += 1
            if not derived:
                if file.read().strip():
                    raise ValueError("trailing data after the empty clause")
                return count
    raise ValueError("empty clause missing")


if __name__ == '__main__':
    clauses = formula()
    if len(sys.argv)>1 and sys.argv[1]=='--dimacs':
        print('p cnf',117,len(clauses))
        for c in clauses:
            print(*c,0)
    else:
        n = check(clauses, Path(__file__).with_name('six-local.lrat'))
        print(f"Verified all 13 pivot positions: 117 variables, {len(clauses)} clauses, {n} RUP additions.")
