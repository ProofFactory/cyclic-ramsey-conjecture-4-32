"""Check the rank-position lemma on small complete graphs and the parameter margins."""
from itertools import combinations, product
from random import Random


def bound(u, r, h, m):
    if h == m:
        return u + m - 2
    return u - 1 + h + (2*(m-h)-1)*(r-1)


def check_graph(n, red):
    depth = [[0]*n for _ in range(n)]
    for size in range(2, n + 1):
        for i in range(n - size + 1):
            j = i + size - 1
            depth[i][j] = max(depth[i+1][j], depth[i][j-1],
                              depth[i+1][j-1] + ((i,j) in red))
    f, g = [1]*n, [1]*n
    for i in range(n):
        f[i] = 1 + max((f[j] for j in range(i) if (j,i) not in red), default=0)
    for i in reversed(range(n)):
        g[i] = 1 + max((g[j] for j in range(i+1,n) if (i,j) not in red), default=0)
    tested = 0
    for m in range(max(2, depth[0][-1]+1), n//2+2):
        for ranks in (g, f[::-1]):
            for r in range(2, max(ranks)+1):
                qualifying = [i for i, rank in enumerate(ranks) if rank >= r]
                for u, i in enumerate(qualifying, 1):
                    for h in range(1, 1+min(m,len(qualifying)-u+1)):
                        assert i <= bound(u,r,h,m)
                        tested += 1
    return tested


def main():
    checks = 0
    n = 5
    edges = list(combinations(range(n), 2))
    for choices in product((False, True), repeat=len(edges)):
        checks += check_graph(n, {edge for edge, keep in zip(edges, choices) if keep})
    rng = Random(37)
    for n in (8, 13, 25):
        edges = list(combinations(range(n), 2))
        for _ in range(100):
            checks += check_graph(n, {e for e in edges if rng.random()<0.35})
    print(f"Checked {checks} ordered rank-position bounds in 1,324 colorings.")
    rates = 0
    for m in range(3,201):
        for F in range(3,2*m+3):
            for odd in (False,True):
                b = 2*F-int(odd)
                if odd:
                    if F<m+4:
                        continue
                elif F>m or (b<m+6 and not F==m>=5):
                    continue
                L = ((2*m-1)*(b-1)+1)//2
                g, f = F-int(odd), F
                position = []
                for r in (g,f):
                    A = L - (2*m-2)*(r-1)-2
                    assert A >= m
                    position.append(bound(m,r,min(m,A-m+1),m))
                assert sum(position)+1 < L
                rates += 1
    print(f"Checked {rates} claimed parity parameters for 3 <= m <= 200.")


if __name__=='__main__':
    main()
