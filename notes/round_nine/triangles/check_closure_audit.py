"""Independent finite controls for the four-path translation and charge."""
from fractions import Fraction
from itertools import combinations


def gap_rows(n, anchors):
    anchors = sorted(anchors)
    return [[(a+i)%n for i in range(1,(b-a)%n)]
            for a,b in zip(anchors,anchors[1:]+anchors[:1])]


def check_defect_shift():
    parity_cases = steps = boundary_hits = 0
    for gap_size in range(2,25):
        for u,v in combinations(range(1,gap_size+1),2):
            left = list(range(gap_size+1))
            right = list(range(1,gap_size+2))
            def ideal(row):
                if len(row)%2:
                    return len([x for x in row if x!=u])//2 == len(row)//2
                return all((a,b)!=(u,v) for a,b in zip(row,reversed(row)) if a<b)
            assert ideal(left) or ideal(right)
            parity_cases += 1
    for m in range(2,13):
        n = 6*m-1
        lengths = (2*m,2*m-2,2*m-2)
        anchors = (0,lengths[0]+1,lengths[0]+lengths[1]+2)
        for block,initial in enumerate(gap_rows(n,anchors)):
            for u,v in combinations(initial,2):
                center_sum = initial[0]+initial[-1]
                direction = 1 if center_sum >= u+v else -1
                old_anchors = anchors
                old_rows = gap_rows(n,anchors)
                for tick in range(1,n):
                    new_anchors = tuple((x+direction)%n for x in old_anchors)
                    new_rows = gap_rows(n,new_anchors)
                    # Sorting anchors may cyclically permute the list of gaps.
                    for row in new_rows:
                        prior = next(p for p in old_rows if (p[0]+direction)%n==row[0])
                        assert len(prior)==len(row)
                        gained = set(row)-set(prior)
                        assert gained <= set(old_anchors) and len(gained)==1
                    internal = [r for r in new_rows if u in r and v in r]
                    steps += 1
                    if not internal:
                        assert u in new_anchors or v in new_anchors
                        boundary_hits += 1
                        break
                    row, = internal
                    assert len(row)==lengths[block]
                    assert row.index(u)+row.index(v)!=len(row)-1
                    old_anchors,old_rows=new_anchors,new_rows
                else:
                    raise AssertionError("defect did not leave")
    return parity_cases,steps,boundary_hits


def check_triangle_rules():
    n=6
    vertices=range(n)
    edge={c:1<<i for i,c in enumerate(combinations(vertices,2))}
    def e(a,b):
        return edge[tuple(sorted((a,b)))]
    paths=[]
    for v in combinations(vertices,4):
        perimeter=[e(v[i],v[(i+1)%4]) for i in range(4)]
        full=sum(perimeter)
        paths.extend(full^x for x in perimeter)
    triples=[(q,sum(e(a,b) for a,b in combinations(q,2))) for q in combinations(vertices,3)]
    graphs=tests=0
    for blue in range(1<<len(edge)):
        if any(blue&path==path for path in paths):
            continue
        graphs+=1
        occupied=set()
        for tri,mask in triples:
            if blue&mask!=mask:
                continue
            assert occupied.isdisjoint(tri)
            occupied.update(tri)
            for k,row in enumerate(gap_rows(n,tri)):
                a,b,c=tri[k],tri[(k+1)%3],tri[(k+2)%3]
                for x in row:
                    assert not blue&(e(x,a)|e(x,b))
                    if blue&e(x,c):
                        assert all(not blue&e(x,y) for y in row if y!=x)
                    tests+=1
    return graphs,tests


def check_charging(adj,triangles,k):
    n=len(adj)
    assert n==3*k-1
    for a,b,c,d in combinations(range(n),4):
        assert adj[a][b]+adj[b][c]+adj[c][d]+adj[d][a]<=2
    actual={frozenset((a,b,c)) for a,b,c in combinations(range(n),3)
            if adj[a][b] and adj[b][c] and adj[c][a]}
    assert actual=={frozenset(t) for t in triangles}
    anchors={x for q in triangles for x in q}
    U=[v for v in range(n) if v not in anchors]
    y=k-len(triangles)
    x={v:sum(adj[v])-k for v in U}
    delta={v:len(triangles)-sum(adj[v][w] for w in anchors) for v in U}
    a=max(x.values())
    assert a>0 and all(z>=0 for z in delta.values())
    cap=Fraction(a,y+a)
    received={v:Fraction(0) for v in U}
    for v in U:
        nbr=[w for w in U if adj[v][w]]
        assert len(nbr)==y+x[v]+delta[v]
        assert all(x[v]+x[w]<=0 for w in nbr)
        if x[v]>0:
            rate=Fraction(x[v],y+x[v])
            assert rate*len(nbr)>=x[v]
            for w in nbr:
                received[w]+=rate
    for v in U:
        if x[v]>=0:
            assert received[v]==0
        else:
            z=-x[v]
            rate=Fraction(min(a,z),y+min(a,z))
            assert received[v]<=rate*(y-z+delta[v])<=z+cap*delta[v]
    X=sum(x.values())
    h=sum(delta.values())
    assert X<=a*(y-1-2*a) and X<=cap*h
    if X>0:
        assert cap<Fraction(1,3)
    return X,h


def blank(n):
    return [bytearray(n) for _ in range(n)]


def link(adj,v,w):
    adj[v][w]=adj[w][v]=1


def add_triangles(adj,triangles):
    for q in triangles:
        for v,w in combinations(q,2):
            link(adj,v,w)


def graph_controls():
    stars=0
    for k in (4,6,8):
        for t in range(4):
            n=3*k-1
            tri=[(3*i,3*i+1,3*i+2) for i in range(t)]
            for leaves in range(k+1,min(2*k-1,n-3*t-1)+1):
                adj=blank(n)
                add_triangles(adj,tri)
                center=3*t
                for v in range(center+1,center+leaves+1):
                    link(adj,center,v)
                check_charging(adj,tri,k)
                stars+=1
    # Positive-X example: H, C, A, L, B are five consecutive groups.
    y=t=13
    k=t+y
    H=range(23)
    C=range(23,36)
    A=range(36,49)
    L=range(49,64)
    B=range(64,77)
    adj=blank(3*k-1)
    tri=list(zip(A,B,C))
    add_triangles(adj,tri)
    for v in H:
        for w in (*A,*L):
            link(adj,v,w)
    X,h=check_charging(adj,tri,k)
    assert (X,h)==(1,195)
    return stars,X,h


if __name__=='__main__':
    graphs,tests=check_triangle_rules()
    print(f"Checked {tests} gap vertices in {graphs} four-path-free six-vertex colorings.")
    p,s,hits=check_defect_shift()
    print(f"Checked {p} augmented defects and {s} shifts ending in {hits} boundary hits.")
    stars,X,h=graph_controls()
    print(f"Verified charges on {stars} star controls and a 77-vertex control with X={X}, h={h}.")
