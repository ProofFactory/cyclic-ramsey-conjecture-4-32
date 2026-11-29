"""Independently check the algebraic band endpoints and the two-deletion slide."""
from check_band_ranges import inequalities_cover, population


def shell_projections(m, b, smaller, larger):
    d = 2*m - 1
    projections = set()
    for p in range(1,b):
        for s in range(1,b):
            if smaller > (d-1)*p + min(p,2) or larger > (d-1)*s + min(s,2):
                continue
            excess = p+s-b
            if min(p,s) >= 2*m and excess >= 2*m-2:
                continue
            def width(size,t):
                return next(a for a in range(1,t+1) if population(size,t,a,d) >= m)
            a, c = width(smaller,p), width(larger,s)
            if p > 2*a+2*m-4 and s > 2*c+2*m-4:
                continue
            proved = False
            # Disjoint directional bands. Count an internal clique inside cross pairs.
            for x in range(1,p+1):
                for y in range(1,s+1):
                    if p <= 2*x+2*m-4 or s <= 2*y+2*m-4 or x+y > excess+2:
                        continue
                    left = population(smaller,p,x,d)
                    right = population(larger,s,y,d)
                    for shells in range(1,min(left,right,m)+1):
                        a_clique = (left-shells+x-1)//x
                        b_clique = (right-shells+y-1)//y
                        if shells+max(a_clique,b_clique)//2 >= m:
                            proved = True
            if not proved:
                projections.add((p,s))
    return projections


if __name__ == "__main__":
    for m in range(3,16):
        tol = 6*m-6 if m >= 4 else 13
        threshold = 12 if m == 3 else 17 if m == 4 else 6*m - 8
        for b in range(threshold,tol):
            if not inequalities_cover(m,b):
                raise ValueError(("two-sided bands",m,b))
    surviving = shell_projections(3,11,25,26)
    if surviving != {(6,8)}:
        raise ValueError(surviving)
    if any((p-e,s) in surviving and (s-f,p) in surviving
           for p in range(1,11) for s in range(1,11) for e in (0,1) for f in (0,1)):
        raise ValueError("compatible adjacent half cuts at b=11")
    print("Boundary band arithmetic checked at m=3 through 15.")
    print("For (25,26) shallow intervals at b=11 only (6,8) survives; adjacent cuts are incompatible.")
