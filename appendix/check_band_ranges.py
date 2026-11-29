"""Check sufficient local band inequalities over all possible path maxima."""
from itertools import product


def population(size, t, w, d):
    # At most two full levels, and every level is nonempty.
    return max(w, size - (d - 1) * (t - w) - min(2, t - w))


def inequalities_cover(m, b):
    d = 2 * m - 1
    total = d * (b - 1) + 1
    left, right = total // 2, (total + 1) // 2
    for p, s in product(range(1, b), repeat=2):
        if left > (d - 1) * p + min(p, 2) or right > (d - 1) * s + min(s, 2):
            continue
        excess = p + s - b
        if min(p, s) >= 2*m and excess >= 2*m-2:
            continue
        # Longest-path ranks are nonempty, and both intervals contain >= m vertices.
        first = next(w for w in range(1, p + 1) if population(left, p, w, d) >= m)
        second = next(w for w in range(1, s + 1) if population(right, s, w, d) >= m)
        if p > 2*first + 2*m-4 and s > 2*second + 2*m-4:
            continue  # The original join lemma applies in both directions.
        success = False
        for a in range(1, min(p, (p - 2*m + 3) // 2) + 1):
            A = population(left, p, a, d)
            for c in range(1, min(s, (s - 2*m + 3) // 2, excess + 2 - a) + 1):
                B = population(right, s, c, d)
                # Under a+c<=E+2 all cross pairs are red in either orientation.
                for h in range(1, min(m, A, B) + 1):
                    inner = max(((A - h + a - 1) // a) // 2,
                                ((B - h + c - 1) // c) // 2)
                    if h + inner >= m:
                        success = True
                        break
                if success:
                    break
            if success:
                break
        if not success:
            return False
    return True


if __name__ == '__main__':
    for m in range(3, 16):
        tail = 6*m - 6 if m >= 4 else 13
        covered = [b for b in range(2*m + 1, tail) if inequalities_cover(m, b)]
        print(f"m={m}: {covered}; analytic tail starts at {tail}")
