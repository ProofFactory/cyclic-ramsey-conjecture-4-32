"""Test the circular split against literal red matchings in small graph families."""
from collections import Counter
from itertools import combinations


def check(n, m):
    ids = {pair: i for i, pair in enumerate(combinations(range(n), 2))}

    def edge(a, b):
        return 1 << ids[tuple(sorted((a % n, b % n)))]

    def pattern(seq):
        return sum(edge(a, b) for a, b in zip(seq[:len(seq)//2], reversed(seq)))

    def linear(start, length):
        return [pattern(xs) for xs in combinations(range(start, start + length), 2 * m)]

    long = (n + 1) // 2
    supports = {(start, size): linear(start, size)
                for start in range(n) for size in {long, long - 1, n - long}}
    cyclic = set()
    for chosen in combinations(range(n), 4 * m):
        for shift in range(2 * m):
            cyclic.add(pattern(chosen[shift:] + chosen[:shift]))

    palette = set()
    for start in (0, 1, n // 2):
        for j in range(m):
            palette.add(edge(start + j, start + 2*m - 1 - j))
    for j in range(min(n, 4)):
        palette.add(edge(j, j + 1))
    graphs = [0]
    for bit in sorted(palette):
        graphs += [g | bit for g in graphs]
    # Cyclic families include examples with every longer arc heavy at odd order.
    for distance_mask in range(1 << (n // 2)):
        graphs.append(sum(1 << ix for (a, b), ix in ids.items()
                          if distance_mask & (1 << (min(b-a, n-b+a) - 1))))

    outcomes = Counter()
    for red in graphs:
        if any(red & c == c for c in cyclic):
            outcomes['contains larger matching'] += 1
            continue

        def heavy(i, length):
            return any(red & c == c for c in supports[i % n, length])

        flags = [heavy(i, long) for i in range(n)]
        if not any(flags):
            tag = 'all light'
            pieces = (0, long - 1), (long, n - long)
        elif all(flags):
            if n % 2 == 0:
                raise ValueError('all antipodal half arcs heavy')
            tag = 'all heavy'
            pieces = (0, n - long), (n - long, n - long)
        else:
            tag = 'transition'
            i = next(i for i in range(n) if flags[i] and not flags[(i+1) % n])
            pieces = (i + 1, long - 1), (i + long, n - long)
        first, second = pieces
        sets = [{j % n for j in range(i, i+s)} for i, s in pieces]
        if (sets[0] & sets[1] or len(sets[0] | sets[1]) != n - 1 or
                abs(first[1] - second[1]) > 1 or any(heavy(i, s) for i, s in pieces)):
            raise ValueError((n, m, red, pieces))
        outcomes[tag] += 1
    return outcomes


if __name__ == '__main__':
    total = Counter()
    for m in (2, 3):
        for n in (4*m, 4*m + 1, 4*m + 2):
            total.update(check(n, m))
    print(f"{sum(total.values())} graph inputs checked")
    for key in ('all light', 'transition', 'all heavy', 'contains larger matching'):
        print(key, total[key])
