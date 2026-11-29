"""Regenerate the fixed 30-position rank formula and verify its positive-hint LRAT proof."""
from itertools import combinations, product
from pathlib import Path
import lzma


def require(condition, message):
    if not condition:
        raise ValueError(message)


def formula():
    order = 30
    variable_count = 0
    clauses = []

    def variable():
        nonlocal variable_count
        variable_count += 1
        return variable_count

    def cyclic_ranks():
        # Row [a] means rank at least a+1; [0] is implicitly true.
        return [[None] + [variable() for _ in range(1, 6)] for _ in range(order)]

    first_cut = cyclic_ranks()
    red = {pair: variable() for pair in combinations(range(order), 2)}

    def constrain_cut(ranks, opening):
        for row in ranks:
            for a in range(2, 6):
                clauses.append([-row[a], row[a-1]])
        for i, j in combinations(range(order), 2):
            edge = red[tuple(sorted(((opening+i) % order, (opening+j) % order)))]
            for a in range(6):
                prior = [-ranks[i][a]] if a else []
                later = [ranks[j][a+1]] if a+1 < 6 else []
                clauses.append([edge, *prior, *later])

    constrain_cut(first_cut, 0)

    # D[L,i,h] lower-bounds the existence of a clockwise h-nest.
    depth = {}
    for length in range(2, order+1):
        for i in range(order):
            following = (i+1) % order
            last = (i+length-1) % order
            edge = red[tuple(sorted((i, last)))]
            for h in range(1, min(length//2, 5)+1):
                target = depth[length, i, h] = variable()
                for start in (i, following):
                    child = depth.get((length-1, start, h))
                    if child:
                        clauses.append([-child, target])
                inner = [-depth[length-2, following, h-1]] if h > 1 else []
                clauses.append([-edge, *inner, target])
            if length >= 12:
                clauses.append([-edge, -depth[length-2, following, 5]])
    for opening in range(3, order, 3):
        constrain_cut(cyclic_ranks(), opening)

    true = variable()
    clauses.append([true])

    def add(*terms):
        if true not in terms:
            clauses.append([term for term in terms if term != -true])

    def local_ranks():
        # Row indices are the actual thresholds 1,...,5. Thresholds 1 and 6
        # use the fixed constants true and false.
        rows = [[true, true] + [variable() for _ in range(2, 6)] + [-true]
                for _ in range(15)]
        for row in rows:
            for h in range(3, 6):
                add(-row[h], row[h-1])
        return rows

    def full_levels(rows):
        exact = []
        for row in rows:
            entries = []
            for h in range(1, 6):
                same = variable()
                add(-same, row[h])
                add(-same, -row[h+1])
                add(-row[h], row[h+1], same)
                entries.append(same)
            exact.append(entries)

        prefix, suffix = [], []
        for ordered, counts in ((exact, prefix), (list(reversed(exact)), suffix)):
            prior = [[true] + [-true]*6 for _ in range(5)]
            for entries in ordered:
                now = [[true] + [variable() for _ in range(6)] for _ in range(5)]
                for h in range(5):
                    for k in range(1, 7):
                        # count_now >= k iff count_prior >= k or
                        # (this entry has the label and count_prior >= k-1).
                        add(-prior[h][k], now[h][k])
                        add(-entries[h], -prior[h][k-1], now[h][k])
                        add(-now[h][k], prior[h][k], entries[h])
                        add(-now[h][k], prior[h][k], prior[h][k-1])
                    add(-now[h][6])
                counts.append([row[5] for row in now])
                prior = now
        for a, b, c in combinations(prefix[-1], 3):
            add(-a, -b, -c)
        return prefix, suffix

    forward, backward = [], []
    for opening in (0, 15):
        F, G = local_ranks(), local_ranks()
        for i in range(15):
            for h in range(1, 6):
                add(-F[i][h], -G[i][7-h])
        for i, j in combinations(range(15), 2):
            edge = red[opening+i, opening+j]
            for h in range(1, 6):
                add(edge, -F[i][h], F[j][h+1])
                add(edge, -G[j][h], G[i][h+1])
        for six in combinations(range(15), 6):
            add(*[-red[opening+i, opening+j] for i, j in zip(six[:3], reversed(six[3:]))])
        first_F, last_F = full_levels(F)
        first_G, last_G = full_levels(G)
        for k in range(5, 11):
            # Prefix contains k vertices and suffix contains 15-k vertices.
            for u, v in product(first_F[k-1]+first_G[k-1], last_F[14-k]+last_G[14-k]):
                add(-u, -v)
        forward.append(F)
        backward.append(G)

    for i, j in product(range(15), repeat=2):
        edge = red[i, 15+j]
        for h in range(2, 6):
            add(edge, -forward[0][i][h], -backward[1][j][7-h])
            add(edge, -backward[0][i][h], -forward[1][j][7-h])
    return variable_count, clauses


def replay():
    variables, inputs = formula()
    require((variables, len(inputs)) == (9826, 69011), 'unexpected input dimensions')
    clauses = dict(enumerate(inputs, 1))
    assigned = [0]*(variables+1)
    additions = 0
    hints_used = 0
    used = set()
    last_id = len(inputs)
    ended = False
    with lzma.open(Path(__file__).with_name('low_low.lrat.xz'), 'rt') as stream:
        for line in stream:
            fields = list(map(int, line.split()))
            new_id = fields[0]
            delimiter = fields.index(0, 1)
            target = fields[1:delimiter]
            hints = fields[delimiter+1:-1]
            require(fields[-1] == 0 and new_id > last_id and hints and not ended,
                    'malformed proof line')
            changed = []
            for literal in target:
                v = abs(literal)
                require(1 <= v <= variables and not assigned[v], 'bad conclusion literal')
                assigned[v] = -1 if literal > 0 else 1
                changed.append(v)
            for index, identifier in enumerate(hints):
                require(0 < identifier < new_id and identifier in clauses, 'unknown antecedent')
                if identifier <= len(inputs):
                    used.add(identifier)
                candidate = 0
                for literal in clauses[identifier]:
                    v = abs(literal)
                    value = assigned[v]
                    require(not (value and (value > 0) == (literal > 0)), 'satisfied antecedent')
                    if not value:
                        require(candidate == 0 or candidate == literal, 'nonunit antecedent')
                        candidate = literal
                if candidate:
                    require(index+1 < len(hints), 'missing terminal conflict')
                    assigned[abs(candidate)] = 1 if candidate > 0 else -1
                    changed.append(abs(candidate))
                else:
                    require(index+1 == len(hints), 'premature conflict')
            for v in changed:
                assigned[v] = 0
            clauses[new_id] = target
            last_id = new_id
            hints_used += len(hints)
            additions += 1
            ended = not target
    require(ended, 'proof does not end in the empty clause')
    print(f'Checked {len(inputs):,} input clauses using {variables:,} variables.')
    print(f'Verified {additions:,} proof additions, {hints_used:,} positive hints, '
          f'and the final empty clause; {len(used):,} input clauses were used.')


if __name__ == '__main__':
    replay()
