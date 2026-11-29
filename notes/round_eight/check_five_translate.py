"""Replay the geometric disjointness implications for the five-block translation."""
def verify(m):
    d, n = 2*m-1, 8*m-2
    h = n//2
    offsets = (0,m,m+d,m+2*d)
    lengths = (m+d,2*d,2*d,m+d)
    def arc(s,j):
        return (s+offsets[j-1])%n, lengths[j-1]
    def disjoint(a,b):
        i,p = arc(*a)
        j,q = arc(*b)
        return (i-j)%n >= q and (j-i)%n >= p
    def reflect(s,j):
        i,p = arc(s,j)
        return (-i-p+1)%n,p
    for j in range(1,5):
        for step in (h-1,h,h+1):
            assert disjoint((0,j),(step,j))
        for s in (0,1,3*m):
            assert reflect(s,j) == arc(2-s,5-j)
    assert {(j,k) for j in range(1,5) for k in range(1,5)
            if abs(j-k)>=2 and not disjoint((0,j),(1,k))} == {(3,1),(4,2)}
    heavy = {(0,3),(1,1)}
    def force(s,survivor,blockers):
        assert set(blockers) == set(range(1,5))-{survivor}
        for k, other in blockers.items():
            assert other in heavy and disjoint((s,k),other)
        heavy.add((s,survivor))
    force(3*m,3,{1:(1,1),2:(1,1),4:(0,3)})
    for x in range(2*m,3*m):
        force(x,3,{1:(3*m,3),2:(1,1),4:(0,3)})
    for z in range(2,m):
        force(z,1,{2:(z+d,3),3:(1,1),4:(z-1,1)})
    assert {(2*m,3),(m-1,1)} <= heavy and disjoint((2*m,3),(m-1,1))
    return len(heavy)


if __name__=='__main__':
    count = sum(verify(m) for m in range(3,1001))
    print(f"Verified reflection, the two jumps and {count} heavy-window entries for 3 <= m <= 1000.")
