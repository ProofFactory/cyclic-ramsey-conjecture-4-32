"""Small boundary controls for the last four-path proof; no search over large colorings."""
from collections import Counter
from fractions import Fraction
from itertools import combinations

def circle_gaps(n, anchors):
    return [[(a+j)%n for j in range(1,(anchors[(i+1)%3]-a)%n)] for i,a in enumerate(anchors)]

def mirror(window):
    return {frozenset((a,b)) for a,b in zip(window[:len(window)//2],reversed(window))}

def translations():
    cases = first_exit = ties = 0
    for k in (4,6,12):
        n=3*k-1
        for big in range(3):
            spans=[k if i==big else k-2 for i in range(3)]
            for origin in (0,n-2):
                anchors=[origin]
                for length in spans[:2]: anchors.append((anchors[-1]+length+1)%n)
                initial=circle_gaps(n,anchors)
                assert list(map(len,initial))==spans
                for index,gap in enumerate(initial):
                    for p,q in combinations(range(len(gap)),2):
                        defect=frozenset((gap[p],gap[q]))
                        pre=[anchors[index],*gap]
                        post=[*gap,anchors[(index+1)%3]]
                        for row in (pre,post):
                            if len(row)%2:
                                # Dropping a defect endpoint gives the ideal red clique pairing.
                                assert defect not in mirror([v for v in row if v!=gap[p]])
                        # Independently test both directions by explicit vertex lists.
                        good=[]
                        for sign in (-1,1):
                            now=initial;valid=True
                            for step in range(1,n+1):
                                shifted=[(a+sign*step)%n for a in anchors]
                                new=circle_gaps(n,shifted)
                                for j in range(3):
                                    assert len(set(new[j])-set(now[j]))==1
                                    incoming=(anchors[(j+1)%3]+sign*(step-1))%n if sign==1 else (anchors[j]+sign*(step-1))%n
                                    assert set(new[j])-set(now[j])=={incoming}
                                if any(defect in mirror(w) for w in new):
                                    valid=False; break
                                if not defect<=set(new[index]):
                                    assert any(v in shifted for v in defect)
                                    assert not any(defect<=set(w) for w in new)
                                    first_exit+=1
                                    break
                                now=new
                            else: raise AssertionError("defect never left")
                            if valid:good.append(sign)
                        mid_sign=len(gap)-1-p-q
                        permitted=[1] if mid_sign>0 else [-1] if mid_sign<0 else [-1,1]
                        assert set(permitted)<=set(good)
                        if mid_sign==0:ties+=1
                        cases+=1
    print(f"Single-edge gap cases {cases}, initially centered {ties}, successful first exits {first_exit}; k=4,6,12, both directions tested.")
    gap=list(range(1,13))
    assert frozenset((7,8)) in mirror([*gap[1:],13])
    assert frozenset((6,7)) in mirror(gap)
    print("At k=12 the wrong first direction can put {7,8} on the mirror, and {6,7} can begin on it.")

def local():
    n=5
    pairs=list(combinations(range(n),2)); ids={t:i for i,t in enumerate(pairs)}
    def bit(u,v):return 1<<ids[tuple(sorted((u,v)))]
    fours=[sum(bit(c[i],c[(i+1)%4]) for i in range(4)) for c in combinations(range(n),4)]
    colorings=anchors=checks=0
    for mask in range(1<<len(pairs)):
        if any((mask&p).bit_count()>=3 for p in fours):continue
        colorings+=1
        tri=[t for t in combinations(range(n),3) if all(mask&bit(x,y) for x,y in combinations(t,2))]
        assert len({v for t in tri for v in t})==3*len(tri)
        for t in tri:
            anchors+=1
            for i,gap in enumerate(circle_gaps(n,t)):
                for v in gap:
                    assert not mask&(bit(v,t[i])|bit(v,t[(i+1)%3]))
                for u,v in combinations(gap,2):
                    if mask&bit(u,v):
                        assert all(not mask&bit(w,x) for w in (u,v) for x in t)
                        checks+=1
    print(f"K5: all 1024 colorings tested; {colorings} four-path-free, {anchors} triangle occurrences, {checks} internal blue edge occurrences.")

def partitions():
    defects = sizes = 0
    for n in (11,17,35):
        m=(n+1)//6
        for length in range(n-2):
            gap=list(range(1,length+1))
            for u,v in combinations(gap,2):
                e=frozenset((u,v)); before=[0,*gap]; after=[*gap,length+1]
                if len(before)%2==0:
                    assert not (e in mirror(before) and e in mirror(after))
                else:
                    assert e not in mirror([x for x in before if x!=u])
                defects+=1
        feasible=[]
        for a in range(1,n-1):
            for b in range(1,n-a):
                blocks=(a,b,n-a-b)
                depths=[v//2 for v in blocks]
                if all(u+v<=2*m-1 for u,v in combinations(depths,2)):
                    feasible.append(tuple(sorted(x-1 for x in blocks)))
                sizes+=1
        assert feasible==[(2*m-2,2*m-2,2*m)]*3
    print(f"Complementary augmentations: {defects} one-edge cases. All {sizes} ordered positive size triples leave only the three rotations of the gap profile.")

def near():
    k=12; d=k-1;base=3*d;n=base+1
    def blue(v,w):return max(v,w)<base and min((w-v)%base,(v-w)%base)>=d
    tri=[t for t in combinations(range(n),3) if all(blue(x,y) for x,y in combinations(t,2))]
    hole_counts=Counter(sum(all(not blue(v,x) for x in t) for v in range(n) if v not in t) for t in tri)
    red_bound=blue_bound=0
    for opening in range(n):
        vs=[(opening+i)%n for i in range(n)]
        p=[1]*n; dp=[[0]*n for _ in vs]
        for j in range(n):
            for i in range(j-1,-1,-1):
                blue_edge=blue(vs[i],vs[j])
                if blue_edge:p[j]=max(p[j],p[i]+1)
                dp[i][j]=max(dp[i][j-1],dp[i+1][j],dp[i+1][j-1]+int(not blue_edge))
        red_bound=max(red_bound,dp[0][-1]);blue_bound=max(blue_bound,max(p))
    assert (red_bound,blue_bound,hole_counts)==(11,3,{1:11})
    print("At n=34 the k=12 lower coloring has red depth 11, blue path order 3, and all eleven blue triangles have exactly one hole.")

def cap():
    samples=large=zero=0
    for y in range(1,17):
        for a in range(1,(y-2)//2+1):
            for z in range(1,y+5):
                for delta in range(max(0,z-y),9):
                    r=min(a,z);w=Fraction(r,y+r);c=Fraction(a,y+a)
                    assert (y-z+delta)*w<=z+c*delta and c<Fraction(1,3)
                    samples+=1;large+=z>y;zero+=delta==0
    print(f"Charge cap: {samples} exact rational cases, including {large} with z>y and {zero} with zero missing attachments.")
if __name__=='__main__':
    partitions();translations();local();near();cap()

