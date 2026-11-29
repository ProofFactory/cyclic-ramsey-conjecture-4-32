"""Verify saved all-cuts scalar countermodels directly, without a SAT solver."""
from itertools import product
from functools import lru_cache
import json
import lzma
from pathlib import Path


@lru_cache(None)
def forbidden_light_pair(m,b,l,r,p,s):
    d=2*m-1
    def band(L,t,w):
        return max(w, L-(d-1)*(t-w)-min(2,t-w))
    if min(l,r)<m:
        return False
    a=next(w for w in range(1,p+1) if band(l,p,w)>=m)
    c=next(w for w in range(1,s+1) if band(r,s,w)>=m)
    if p>2*a+2*m-4 and s>2*c+2*m-4:
        return True  # Total length is at least n-1, so the quantile join applies.
    for a,c in product(range(1,p+1),range(1,s+1)):
        if p<=2*a+2*m-4 or s<=2*c+2*m-4 or a+c>p+s-b+2:
            continue
        A,B=band(l,p,a),band(r,s,c)
        for h in range(1,min(A,B,m)+1):
            extra=max(((A-h+a-1)//a)//2,((B-h+c-1)//c)//2)
            if h+extra>=m:
                return True
    return False


def check(m,b,model,radius=None):
    d=2*m-1;q=b-1;n=d*q+2
    D=[[0]+list(map(int,row)) for row in model['depth']]
    P=[[0]+list(map(int,row)) for row in model['path']]
    assert len(D)==len(P)==n and all(len(row)==n+1 for row in D+P)
    assert max(row[n] for row in D)==d
    for i in range(n):
        assert D[i][1]==0 and P[i][1]==1 and D[i][2]+P[i][2]==2
        for l in range(1,n+1):
            k=D[i][l];t=P[i][l]
            assert 0<=k<=min(d,l//2) and 1<=t<=min(q,l)
            assert (2*k+1)*t>=l
            if k<m:
                assert l<=(d-1)*t+min(2,t)
            assert k+D[(i+l)%n][n-l]<=d
            for table in (D,P):
                value=table[i][l]
                for j in (i,(i+1)%n):
                    assert value-1<=table[j][l-1]<=value
            if l>=2 and k>max(D[i][l-1],D[(i+1)%n][l-1]):
                assert k==1+D[(i+1)%n][l-2]
                j=(i+l-1)%n
                assert D[j][n-l+2]>D[(j+1)%n][n-l]
            for left in range(1,l):
                assert t<=P[i][left]+P[(i+left)%n][l-left]
    short_blue=set()
    for i in range(n):
        for a in range(1,(d if radius is None else radius)+1):
            j=(i+a)%n
            if D[i][a+1]==D[(i+1)%n][a-1] or D[j][n-a+1]==D[(j+1)%n][n-a-1]:
                short_blue.add(tuple(sorted((i,j))))
    for i in range(n):
        length=[]
        for j in [(i+h)%n for h in range(n)]:
            arrivals=[v for u,v in length if tuple(sorted((u,j))) in short_blue]
            val=1+max(arrivals,default=0)
            assert val<=P[i][len(length)+1]
            length.append((j,val))
    for total in (n,n-1):
        for l in range(1,total):
            r=total-l
            for i in range(n):
                for j in {(i+l)%n,(i+l+n-total)%n}:
                    p,s=P[i][l],P[j][r]
                    # A longest-path pair with enough disjoint ends gives two nests.
                    assert min(p,s)<2*m or p+s-b<2*m-2
                    if D[i][l]<m and D[j][r]<m:
                        assert not forbidden_light_pair(m,b,l,r,p,s)
    return n,len(short_blue)


if __name__=='__main__':
    with lzma.open(Path(__file__).with_name('all_cuts_models.json.xz'),'rt') as stream:
        models=json.load(stream)
    for b,model in models.items():
        n,forced=check(3,int(b),model)
        print(f'b={b}: {n*n} cyclic intervals verified, {forced} forced-blue short chords')
