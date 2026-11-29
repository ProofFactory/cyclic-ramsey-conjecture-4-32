"""Independent finite and coefficient checks for the two-stack bridge."""
from itertools import combinations


def profiles(total, ranks, full_available=2):
    """All possible level sizes at m=3 using the two-full-level cap."""
    if ranks == 0:
        if total == 0:
            yield ()
        return
    for first in range(1, 6 if full_available else 5):
        remaining = total - first
        if ranks - 1 <= remaining <= 5 * (ranks - 1):
            for tail in profiles(remaining, ranks - 1, full_available - (first == 5)):
                yield (first,) + tail


def finite_ten():
    populations = {}
    for height in range(1, 10):
        sizes = list(profiles(23, height))
        if sizes:
            populations[height] = min(sum(row[4:]) for row in sizes)
    assert set(populations) == {6, 7, 8, 9}
    remaining = set()
    for a in populations:
        for b in populations:
            # All three forward and reverse local arc joins use the same lower counts.
            if all(a - i + b - i >= 10 for i in (0, 1, 2)):
                assert min(a, b) >= 6
            else:
                remaining.add(tuple(sorted((a, b))))
    assert remaining == {(6, 6), (6, 7)}
    assert min(populations[t] for pair in remaining for t in pair) >= 5

    # Paired indices in clockwise order P0,...,P4,Q0,...,Q4 (zero based).
    physical_edges = [(0, 9), (3, 6), (4, 5)]
    for t in (6, 7):
        assert 5 + 5 - 1 > t
        for p, q in physical_edges:
            local_size = p + 1 + 10 - q
            clockwise_size = q - 4 + 5 - p
            assert local_size > t or clockwise_size >= 10
        assert all(p < r < s < q for (p, q), (r, s)
                   in combinations(physical_edges, 2))
    print(f"23-position profiles, heights and rank-at-least-5 minima: {populations}")


def finite_table():
    """Test each finite entry by choosing the number of exterior chords first."""
    table = [(3, (10, 11)), (4, (14, 15, 16)), (5, (19, 20, 21)),
             (6, (25, 26, 27)), (7, (30, 31, 32, 33))]
    checked = 0
    for m, orders in table:
        d = 2*m - 1
        for b in orders:
            total = d*(b-1) + 1
            side_sizes = (total//2, total-total//2)
            data = []
            for n in side_sizes:
                sides = {}
                for t in range(1, b):
                    if n > (d-1)*t+min(2,t):
                        continue
                    bands = {}
                    general = False
                    for depth in range(1, t+1):
                        width = t-depth+1
                        mass = max(width, n-(d-1)*(depth-1)-min(2,depth-1))
                        # Depths increase with the lower threshold. Witness
                        # lengths on this one side are both at least depth.
                        if depth < m or 2*depth-1 <= t:
                            continue
                        for outer in range(m+1):
                            inner = m-outer
                            locally_forced = inner == 0 or 2*(depth-inner+1) >= t+1
                            cyclically_forced = outer == 0 or 2*(depth-outer+1) >= b
                            if locally_forced and cyclically_forced:
                                bands[depth] = (width, mass)
                                general |= mass >= m
                                break
                    sides[t] = (general, bands)
                data.append(sides)
            surviving = []
            for p, (general_p, bands_p) in data[0].items():
                for s, (general_s, bands_s) in data[1].items():
                    if min(p,s) >= 2*m and p+s-2*(m-1) >= b:
                        continue
                    if general_p and general_s:
                        continue
                    contradicted = False
                    for f, (a, A) in bands_p.items():
                        for g, (c, B) in bands_s.items():
                            if f+g < b:
                                continue
                            for h in range(1, min(A,B,m)+1):
                                left_pigeonhole = A-h > a*(2*(m-h)-1)
                                right_pigeonhole = B-h > c*(2*(m-h)-1)
                                if h == m or left_pigeonhole or right_pigeonhole:
                                    contradicted = True
                    if not contradicted:
                        surviving.append((p,s))
            assert surviving == ([(12,14)] if (m,b)==(5,19) else []), (m,b,surviving)
            checked += 1
    print(f"All {checked} finite bridge orders checked, with sole residual (12,14) at m=5,b=19")


def symbolic():
    # J, largest A, widths controlled by C, shifts at A=4,5,...
    table = [(9, 6, 5, (0, 0, 1)), (10, 6, 5, (0, 0, 1)),
             (11, 8, 6, (0, 0, 1, 1, 2)), (12, 8, 6, (0, 0, 0, 1, 2)),
             (14, 10, 7, (0, 0, 0, 0, 1, 2, 3))]

    def lower(slope, constant):
        assert slope >= 0 and 8 * slope + constant >= 0, (slope, constant)

    count = 0
    for J, last_A, C, shifts in table:
        half_constant = (J + 2) // 2
        # N minus the failing-list cap evaluated at 4m-last_A-1 must be >=1.
        lower(last_A + 5 - J, half_constant - last_A - 6)
        assert last_A < J
        assert len(shifts) == last_A - 3
        for A, z in enumerate(shifts, 4):
            count += 1
            D = max(A, J + 3 - A)
            # Path thresholds are 3m+F and 3m+G; heights 4m-A and <=4m-D.
            F, G = 1 - A + z, 1 - C
            lower(1, -z - 1)
            lower(1, C - D - 1)
            for offset, deficit in ((F, A), (G, D)):
                lower(2, offset)                      # 3m+offset >= m
                lower(2, 2 * offset + deficit - 2)     # shared endpoint
                local_offset = 1 + offset + (deficit - 1) // 2
                wrap_count = max(0, 1 + offset + J // 2)
                lower(1, local_offset - 1)
                assert local_offset + wrap_count >= 0
            assert F + G + J >= 0
            extra = int(J == 11 and A == 6)            # use m-1 cross edges here
            if z > extra:
                lower(2 * (A - z) - J + 1,
                      half_constant - 2 * (A - z) - 2 + extra)
            # Second band's count is >=m, or m+v=2m-D+C in the exceptional case.
            lower(2 * C - J + 1 - extra,
                  half_constant - 2 * C - 2 + (D - C if extra else 0))
    print(f"All {count} symbolic rows hold for every integer m >= 8")


if __name__ == "__main__":
    finite_ten()
    finite_table()
    symbolic()
