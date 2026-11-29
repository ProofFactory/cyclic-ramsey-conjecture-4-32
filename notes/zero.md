# Zero excess with a one-vertex blue path on the short side

**Codex, independent structural argument, signed 2026-11-27.** In the shortest-core reduction of [Gemini, §7.2](../gemini/proof.md), take even matching size \(k=2m\), \(m\ge2\). Write \(d=2m-1\) and \(q=b-1\). The zero-excess case with \(p=p'=1\) is impossible whenever \(q\ge 2m\), equivalently \(b\ge2m+1\). This proof uses disjoint long paths and two complementary pieces of the consecutive red clique.

## Hypotheses this argument actually needs

Let \(C\) be a consecutive red clique of \(2m=d+1\) vertices, in order \(c_1,\ldots,c_{d+1}\), followed clockwise by a linear interval \(M\) of \(d(q-1)+1\) vertices. Its linear red nesting depth is at most \(m-1\), and its longest increasing blue path has \(q\) vertices. We prove that the circle contains a cyclic red \(2m\)-nest or a cyclic blue \((q+1)\)-path.

In the reduction \(C=\{u\}\cup L\cup\{v\}\). The two short-side maxima being one makes the two end-augmented intervals red cliques, and \(uv\) is red. The short-side depth \(m-1\) gives \(|L|\ge2m-2\), and the clique capacity of \(L\cup\{v\}\) gives the reverse bound. Thus \(C\) and \(M\) have exactly the orders above. Zero excess makes the long-side maximum \(q=b-1\).

## Long paths remaining after removal of the extreme classes

Assume the two targets are absent. Let \(Y,Z\) be all possible first and last vertices, respectively, of a \(q\)-vertex increasing blue path in \(M\). Each class is a red clique: a blue edge between two possible starts in increasing order would prepend a vertex to the later start's path, and the end argument is symmetric. Every vertex of \(C\) is red to both classes, since prepending it to a path at its start, or appending it to a path at its end, gives a cyclic \((q+1)\)-path otherwise.

We use the following separation fact. In a linear interval of red depth at most \(m-1\), suppose two blue paths with lengths \(a,b\ge m\) have the end of the first strictly before the start of the second. Pair the last \(m\) vertices of the first in reverse order to the first \(m\) vertices of the second in forward order. These \(m\) pairs form a nest, so one pair is blue. It joins the paths, losing at most \(m-1\) vertices from each, to give length at least \(a+b-2(m-1)\). When the end equals the start, direct concatenation gives \(a+b-1\). In particular every \(Y\) lies strictly before every \(Z\), since \(2q-2(m-1)>q\).

Delete \(Y\cup Z\), writing \(S=M\setminus(Y\cup Z)\), \(\alpha=|Y|\), \(\beta=|Z|\). No increasing blue path in \(S\) has \(q\) vertices. Partially order its vertices by increasing blue reachability. An antichain is a red clique and thus has at most \(d\) vertices. By Dilworth's theorem the poset partitions into \(d\) chains, permitting empty chains. A chain of \(j\) comparable vertices refines to a blue increasing path of at least \(j\) vertices. Consequently every chain has length at most \(q-1\), and any chain of exactly \(q-1\) vertices is already a blue path with no intervening vertices needed. If \(\ell\) of the chains have length \(q-1\), then
\[
  d(q-1)+1-\alpha-\beta=|S|\le d(q-2)+\ell,
  \qquad \ell+\alpha+\beta\ge d+1 .
\]
Let \(A,B\) be the first and last vertices of these \(\ell\) vertex-disjoint blue paths. They are paired by their paths, and each set is a red clique by the maximality of length \(q-1\) in \(S\). These statements also hold when \(\ell=0\).

The sets \(D_1=Y\cup A\) and \(D_2=Z\cup B\) are red cliques. For \(a\in A,y\in Y\), a blue \(ay\) with \(a<y\) would prepend \(a\) to a \(q\)-path in \(M\). A blue \(ya\) with \(y<a\) would give a \(q\)-path in \(M\) whose end lies in \(S\), contradicting the definition of \(Z\). Reverse this reasoning for \(B,Z\). Moreover every \(D_1\) vertex precedes every \(D_2\) vertex. Apply the separation fact inside \(S\) to two paths of length \(q-1\) for \(A,B\), using \(2(q-1)-2(m-1)>q-1\). For a mixed pair of lengths \(q,q-1\) use it inside \(M\), since \(q+(q-1)-2(m-1)>q\). These two strict inequalities hold at \(q=2m\) as well.

## Splitting the clique

For a prefix \(P\) of \(C\) use the linear order \(D_2,P\) through the numbering seam. For a suffix \(T\) use \(T,D_1\). When \(P\) precedes \(T\) in \(C\) and the pieces are disjoint, these two vertex sets are supported on disjoint cyclic intervals, because \(D_1\) precedes \(D_2\) in \(M\). If each side has a linear \(m\)-nest, their two endpoint lists \(UU^R,VV^R\) concatenate and rotate to \((U^RV)(U^RV)^R\). This gives the desired red \(2m\)-nest.

Let \(U\) be the smallest prefix length for which \(D_2,P\) has a linear \(m\)-nest. The empty prefix fails since \(D_2\subseteq M\), and the full prefix succeeds since \(C\) is a red \(2m\)-clique. Thus \(1\le U\le d+1\). With this prefix length, the remaining suffix of length \(t=d+1-U\) must fail to give an \(m\)-nest together with \(D_1\). Keep that suffix \(T\), omit \(c_U\), and take the shorter prefix \(P\) of length \(u=U-1\). Now both sides fail and \(t+u=d\).

The suffix \(T\) together with the vertices of \(D_1\) having no blue neighbor in \(T\) is a red clique in \(T,D_1\), so its size is at most \(d\). At least \(t+\ell+\alpha-d\) vertices of \(D_1\) have a blue neighbor in \(T\). They all belong to \(A\), since every \(Y\) is red to \(C\). Similarly at least \(u+\ell+\beta-d\) ends in \(B\) have a blue neighbor in \(P\). These lower bounds sum to
\[
    2\ell+\alpha+\beta-d\ \ge\ \ell+1 .
\]
Therefore one of the \(\ell\) paths has its start blue to a vertex \(c_j\in T\) and its end blue to some \(c_i\in P\). If \(\ell=0\), the cardinality estimate itself is already contradictory. Otherwise \(i<j\): start at \(c_j\), traverse that path in \(M\), then end at \(c_i\) across the numbering cut. The resulting \(q+1\) vertices are distinct and cyclically monotone. This contradiction proves the claim.

## Why a single central interval is insufficient

Take \(C\) in its consecutive order, then \(y\), an interval \(I\) supporting an \((m-1)\)-nest, and \(z\). Knowing that \(y,z\) are both red to \(C\) does not by itself merge the central nest with \(m+1\) edges on \(C\cup\{y,z\}\). That complementary interval reads \(z,C,y\). A full linear nest would have to pair \(z\) with \(y\). Indeed if \(I\) has depth \(m-1\) and lies between them in \(M\), its depth bound forces \(yz\) *blue*. A literal obstruction to this local inference colors only \(C\)'s internal edges, all \(C\)-to-\(\{y,z\}\) edges, and the chosen \((m-1)\)-nest in \(I\) red. On these \(4m\) vertices a cyclic perfect \(2m\)-nest is impossible. The endpoints in \(I\) are consecutive and matched internally, so the complementary endpoints would also have to form a full linear nest. This local example addresses the proposed merge only.

For this proof the smallest remaining orders have \(4\le b\le2m\); the published \(b=3\) endpoint already holds for every even matching size. The argument depends on the strict separation of \(D_1,D_2\) and on the complete consecutive clique supplied by \(p=p'=1\). Other short-side maxima and intermediate excess require additional reasoning.
