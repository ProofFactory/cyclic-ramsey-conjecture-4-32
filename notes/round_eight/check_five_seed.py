"""Verify the main five-block proof's symbolic rows on a bounded range."""
def check(m):
    d,c,n = 2*m-1,3*m-1,8*m-2
    A=lambda x:(x,c)
    H=lambda x:(x,2*d)
    def disjoint(a,b):
        return (a[0]-b[0])%n>=b[1] and (b[0]-a[0])%n>=a[1]
    def row(s):
        return (A(s),H(s+m),H(s+m+d),A(s+m+2*d))
    for s,i,x,bs in ((1,2,H(3*m),(A(5*m),A(5*m),H(0))),
                       (1-m,2,H(2*m),(H(3*m),A(5*m),H(0))),
                       (6*m,3,A(3*m),(H(2*m),H(3*m),A(5*m)))):
        r=list(row(s));y=r.pop(i)
        assert (x[0]-y[0])%n==0 and x[1]==y[1]
        assert all(disjoint(a,b) for a,b in zip(r,bs))
    for diff in range(d-1,c):
        r=row(-1-m-2*d)
        assert all(disjoint(r[i],A(0)) for i in (0,1))
        assert disjoint(r[2],A(diff)) and (r[3][0]+1)%n==0
    assert disjoint(A(0),A(c))

if __name__=='__main__':
    for m in range(2,1001):
        check(m)
    print('Main five-block proof: all seed and propagation inequalities through m=1000 passed.')
