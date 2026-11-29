"""Check path ranks directly on the published odd lower examples."""
from itertools import combinations

def verify(d, q):
    n = d*q
    def blue(a,b):
        return min((a-b)%n,(b-a)%n) >= d
    advance = [next(i for i in range(1,n) if blue(v,(v+i)%n)) for v in range(n)]
    assert advance == [d]*n
    for cut in range(n):
        seq = [(cut+i)%n for i in range(n)]
        for vertices in (seq, list(reversed(seq))):
            counts = [0]*d
            ranks = []
            for i,v in enumerate(vertices):
                r = 1 + max((ranks[j] for j in range(i) if blue(vertices[j],v)),default=0)
                counts[v%d] += 1
                assert r == counts[v%d]
                ranks.append(r)
            assert [ranks.count(a) for a in range(1,q+1)] == [d]*q
    return 2*n

if __name__ == '__main__':
    checks = sum(verify(d,q) for d in (3,5,7,9) for q in (5,6,7,8))
    print(f'Checked all {checks} directed openings on 16 critical lower colorings.')
