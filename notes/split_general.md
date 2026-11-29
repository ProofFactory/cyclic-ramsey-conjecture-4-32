# Two full ranks suffice when separated; three suffice unconditionally

**Codex, structural work package, signed 2026-11-27.** Let \(k=2m\), \(m\ge2\), \(r=2m-1\), \(q=b-1\). At the even conjectured order \(n=rq+2\), suppose a coloring avoids both targets and take a shortest chord \(uv\) in the \((m-1)\)-fold red core. In the clockwise order let \(C=[u,v]\) and let \(M=(v,u)\). Write \(L=(u,v)\). The core argument gives linear red depth at most \(m-1\) on \(M\), while \(C\) has a linear red \(m\)-nest consisting of \(uv\) and its inner \((m-1)\)-nest. On \(M\), write \(f(x)\) for the length of a longest increasing blue path ending at \(x\) and \(s=\max f\). The reachability poset of \(M\) has width at most \(r\), since any incomparable vertices form a red clique. Each level \(K_i=\{x:f(x)=i\}\) is an antichain. A level is full when \(|K_i|=r\).

**Theorem.** Two full levels \(K_i,K_j\), \(i<j\), cannot have every \(K_i\)-vertex strictly before every \(K_j\)-vertex. Consequently at most two levels of \(M\) are full.

## Proof by splitting the short interval

Assume the two full levels have the stated separation. Set
\[
 M^-=\{f\le i\},\quad M^0=\{i\le f\le j\},\quad M^+=\{f\ge j\}.
\]
Every point of smaller rank than a full level is below some member of that level in the blue reachability poset: incomparability to the whole level would enlarge a maximal-size antichain, and comparability in the other direction is prohibited by strict increase of \(f\) along blue paths. The corresponding fact holds for larger ranks. Consequently \(M^-\) lies no later than the last position of \(K_i\), and \(M^+\) no earlier than the first of \(K_j\). The sets \(M^-\) and \(M^+\) are strictly separated in the physical order.

Let \(U\) be the least size of a prefix \(P'\) of \(C\) for which \(M^+,P'\), in clockwise order through the numbering seam, contains a linear red \(m\)-nest. It exists because \(C\) contains such a nest, and \(U>0\) because \(D(M)\le m-1\). Let \(T\) be the suffix after \(P'\). A linear red \(m\)-nest on \(T,M^-\) would lie in a cyclic interval disjoint from the one supporting the nest in \(M^+,P'\). Their union would be a red cyclic \(2m\)-nest. Thus the depth on \(T,M^-\) is at most \(m-1\). Omit the last vertex of \(P'\), calling the shortened prefix \(P\); by minimality, the depth on \(M^+,P\) is also at most \(m-1\).

Partially order each of the following lists by increasing blue reachability within that list:
\[
                (T,M^-),\qquad M^0,\qquad (M^+,P).
\]
All three posets have width at most \(r\), by their linear red depth bounds. The level \(K_i\) remains an antichain in the first and middle lists. Any path between its elements would lie wholly in \(M\) in its original linear order and increase \(f\). Similarly \(K_j\) is an antichain in the middle and last lists. By Dilworth's theorem partition each list into \(r\) chains. Each first chain ends at a different vertex of \(K_i\); it contains one by cardinality, and nothing comparable can follow there since ranks in \(M^-\) are at most \(i\). Each last chain starts at a different vertex of \(K_j\). Each middle chain links a different member of \(K_i\) to a different member of \(K_j\), giving a bijection between the two levels.

Join the three chains at their shared level vertices, producing \(r\) ordered lists of vertices. Each joined list refines to a cyclically monotone blue path: within each part use the paths witnessing comparability; the first part ends at rank \(i\), the middle strictly increases to rank \(j\), and the last proceeds to the ending prefix of \(C\). For an intermediate vertex in \(M\), its rank lies strictly between the ranks of its comparable \(M\) neighbors. Thus the three parts of an individual path have no repeated vertex apart from the shared endpoints identified when joining. All short-side vertices in its first part belong to the suffix \(T\), and those in its last part to the earlier prefix \(P\), so this path fits within one clockwise turn. Equivalently one can concatenate the witnesses from the three induced lists, whose position order within a path is already valid. Refining one path may use a vertex of another path; only the length of each individual path is needed.

Before refinement, these \(r\) joined lists cover all \(n-1\) retained vertices once: the only overlaps among the original three lists were \(K_i,K_j\), identified on joining. Since \(n-1=rq+1\), one list has length at least \(q+1=b\). Its refined blue path contradicts the hypothesis.

## The median test and numerical consequences

If \(K_h\) is full, any vertex of smaller rank is before its median. Otherwise the \(r+1=2m\) positions comprising that vertex and \(K_h\) have a linear red perfect nest: the smaller-rank vertex is in the latter half, so its earlier mirror has greater rank and forces red, and all other pairs are inside the red clique \(K_h\). Likewise any vertex of greater rank is after the median. Three full levels therefore give two separated outer levels via the middle median. This proves the theorem.

Let \(\Delta=rs-|M|\). All but at most two levels have at most \(r-1\) vertices, so
\[
       |M|\le(r-1)s+2,\qquad s\le\Delta+2 .
\]
Using \(|M|=rq-|L|\) gives the sharpened obstruction
\[
       b\le |L|+3-(r-1)(b-1-s).
\]
In particular the [short-arc bound](intermediate.md) gives \(b\le r(4m-4)+3\) in any avoiding coloring. Combined with the known even lower bound, this proves the conjectured equality for every \(b\ge r(4m-4)+4\), for each fixed even matching size \(2m\). These thresholds are sufficient and need not be optimal.

More precisely let \(p\) be the linear blue maximum on \((u,v]\), \(E=p+s-b\) and \(\delta=rp-(|L|+1)\ge0\). Then \(\Delta=r(E+1)-1-\delta\). A necessary condition for avoidance is
\[
       b\le r(E+1)+1+p-E-\delta .
\]
At \(p=2,E=0\) this excludes \(b\ge r+4-\delta\), in particular \(b\ge2m+3\) uniformly. At \(p=2,E=1\) it excludes \(b\ge2r+3-\delta\), in particular \(b\ge4m+1\) uniformly. When there are exactly two full levels, their physical interleaving is necessary. With one or zero full levels the direct gluing proof has insufficient anchors.

## An intrinsic criterion for any shallow interval

The splitting result itself holds for **any** cyclic interval \(M\) of red linear depth at most \(m-1\) in an avoiding coloring at \(n\ge r(b-1)+2\), with arbitrary complementary interval \(C\). If the least prefix \(U\) used above fails to exist, the whole list \(M^+,C\) has depth at most \(m-1\). Use \(P=C,T=\varnothing\); then there is no omitted vertex and the same proof covers all \(n\) vertices. This removes the premise that \(C\) contains a red \(m\)-nest.

The proof works also for two arbitrary size-\(r\) antichains \(K_1,K_2\) of blue reachability in \(M\) when every \(K_1\) vertex is physically before every \(K_2\) vertex. Let \(M^-\) be the downward closure of \(K_1\), \(M^+\) the upward closure of \(K_2\), and \(M^0\) the intersection of the upward closure of \(K_1\) with the downward closure of \(K_2\). Every vertex compares to some member of each antichain by width. All members of \(K_1\) lie below some \(K_2\) member, and conversely all \(K_2\) members lie above some \(K_1\) member. It follows that the three lists cover \(M\), with intersections exactly \(K_1\) and \(K_2\) at their respective interfaces. These lists are order-convex subsets of the reachability poset, so their induced reachability comparabilities agree with the restricted original order. The glued pieces again end or start at their assigned anchors. This proves the same impossibility. In particular, all closed position spans of size-\(r\) antichains in any shallow interval have a common position: they are pairwise intersecting intervals on a line.

This admits a direct test without constructing a particular rank list. For every split of the shallow interval into a prefix and suffix, at least one of the two reachability posets inherited from the interval has width at most \(r-1\).

## Applying the criterion on both arcs

Both \(A=(u,v]\) and \(M\) have red linear depth at most \(m-1\). The intrinsic version therefore bounds the number of full forward ranks by two on *each* list, whether or not its particular complement contains a red \(m\)-nest. Thus
\[
 r(b-1)+1=|A|+|M|\le (r-1)(p+s)+4
                    =(r-1)(b+E)+4.
\]
Equivalently, **every possible excess must satisfy**
\[
                         b\le (r-1)E+r+3 .
\]
In particular all zero-excess configurations are excluded at \(b\ge2m+3\), without restricting \(p\); all configurations of excess one are excluded at \(b\ge4m+1\). The [large-excess argument](intermediate.md) also gives \(E\le r-2\) for \(b\ge2m+1\). Combining the two inequalities forces \(b\le r^2-2r+5\) in that range. Consequently the conjectured even equality holds whenever
\[
 b\ge r^2-2r+6=4m^2-8m+9 .
\]
For \(m\ge2\) this last threshold already satisfies \(b\ge2m+1\). In particular at \(m=3\) the result settles all \(b\ge21\). The odd predecessor theorem provides the required initial core. Equality at these thresholds uses the even lower bound from Kucheriya--Petr--Yan, Proposition 3.9.

## Two deletions reduce the reachability width

The project lead observed a stronger consequence of the arbitrary-antichain criterion. Three disjoint \(r\)-element antichains in a shallow interval cannot exist, even if their physical spans overlap. Restrict the ambient reachability order to their \(3r\) vertices. A chain hits each antichain at most once, so the restricted poset has height at most three. Its three intrinsic height levels have size exactly \(r\), by the width bound. Give each position its intrinsic height within this restricted poset. A blue edge between these selected positions is an ambient comparability and increases the height. The median proof above is therefore valid for these new ordered labels. It separates the first and third height levels physically, contradicting the arbitrary-antichain criterion.

Here is a direct proof that at most two vertices meet all \(r\)-element antichains. Choose an \(r\)-chain partition of the poset and describe each \(r\)-antichain as a tuple with one entry on each chain. The family \(\mathcal L\) of these tuples is closed under coordinatewise minimum and maximum. For the minimum, if the chosen entry on chain \(i\) preceded the chosen entry on chain \(j\) in the poset, take the original antichain supplying entry \(i\). Its own entry on chain \(j\) is at least the chosen minimum there. Transitivity would compare two members of that antichain. Reversing the order gives the maximum statement.

If \(\mathcal L\) is nonempty let \(a=\min\mathcal L\) and \(b'=\max\mathcal L\) coordinatewise. If they share a coordinate, that single vertex meets every member. Otherwise, suppose that no pair of vertices \(\{a_i,b'_j\}\) meets every member. For every \(i,j\) there is a tuple \(x^{ij}\) with \(x^{ij}_i>a_i\) and \(x^{ij}_j<b'_j\). Fix \(i\) and take the minimum of \(x^{ij}\) over \(j\). Its \(i\)-th coordinate is still greater than \(a_i\), and all coordinates are strictly below those of \(b'\). Taking the maximum of the resulting tuples over \(i\) now gives \(c\in\mathcal L\) with \(a_h<c_h<b'_h\) for every \(h\). The three full antichains \(a,c,b'\) would be vertex-disjoint, a contradiction. Hence some pair meets all full antichains. The induced subposet on the remaining vertices has width at most \(r-1\), so \(r-1\) chains cover all but at most two vertices of the ambient reachability poset. Refining these comparabilities into blue paths may reuse deleted vertices or vertices of another chain. An ambient chain attaining the original maximum order \(s\) already is a blue path.

For reference, the full packing–covering identity also follows from the conjugate partitions for maximum unions of chains and antichains. The preceding argument proves precisely the two-deletion case needed here using only Dilworth's theorem. [C. Greene, *Some partitions associated with a partially ordered set*, JCTA 20 (1976), 69–79](https://www.sciencedirect.com/science/article/pii/0097316576900789).

## Improved bounds at short-side maximum two

Let \(\Delta=rs-|M|\) and let \(Y,Z\) be the first and last vertices of longest blue paths in \(M\). Write \(\delta_Y=r-|Y|\) and \(\delta_Z=r-|Z|\). If \(\lambda\) of the \(r-1\) covering chains have full length \(s\), then
\[
 |M|-2\le (r-1)(s-1)+\lambda,\qquad
 \delta_Y,\delta_Z\le\Delta-s+3 .
\]
Indeed the ends of these disjoint full-length chains are distinct in each extremal class, and their paths use actual edges. Ordinary rank capacity independently gives \(\delta_Y,\delta_Z\le\Delta\).

Apply the [short-side cut lemma](two_rank/short-cut.md) when \(p=2\), choosing orientation so the other end-augmented short list also has height at most two. Its geometric condition on \(M\) holds for \(s\ge r\).

* At \(E=0\), \(s=b-2\), \(\Delta\le r-1\), and the short-cut parameter there is \(\Delta+1\). For \(s\ge r\) both extremal deficits are at most two. They sum to at most \(\Delta+2\): for \(\Delta\ge2\) use \(2+2\le\Delta+2\), and for \(\Delta\le1\) use the ordinary deficit bounds. Both individual conditions follow from \(\delta_Y,\delta_Z\le\Delta\). Hence this subcase is impossible for \(b\ge2m+1\).
* At \(E=1\), \(s=b-1\), \(\Delta=|L|\le2r-1\), and the short-cut parameter equals \(\Delta-r+1\). Its individual inequalities follow from \(\delta_Y,\delta_Z\le\Delta-s+3\) when \(s\ge r+3\), and its sum inequality follows when \(2s\ge\Delta+r+4\). These hypotheses ensure the short-cut parameter is positive since the avoiding case requires \(s\le\Delta+2\). Uniformly \(s\ge3m\) suffices for \(m\ge2\). Thus this subcase is impossible for \(b\ge3m+1\).

For the balanced lists of [the tail argument](propagation/balanced-tail-audit.md), the same full-level restriction also improves its rank count. When the two bands fail to separate, use its wider band width \(a\), narrower width \(c\), and height \(t\). The top \(a-1\) levels in the wider direction have at most \(m-1\) vertices total. The other \(t-a+1\) levels have size at most \(r-1\) with at most two extra vertices. Since \(t\le a+c+2m-4\) and \(c\le m\),
\[
 |S|\le (r-1)(t-a+1)+2+(m-1)\le (r-1)(3m-3)+m+1 .
\]
Whenever the smaller balanced list exceeds this bound, the two lists separate their bands and the two join nests from the cited argument give the target. At \(b=6m-6\) the smaller list has \(6m^2-10m+4\) vertices, exceeding the displayed \(6m^2-11m+7\) for every \(m\ge4\). At \(m=3\) the bound is 28 and \(b=13\) gives 30 vertices. These give sufficient all-coloring tail bounds in their respective ranges.

At \(p=2,E=1\) a further saving uses the whole short interval, since \(s=b-1\) makes *every* short vertex red to \(Y\) and \(Z\). If a neighboring red clique has \(a\) vertices, a proper block of \(C\) of length
\[
 g(a)=
 \begin{cases}
 m,&a\ge m,\\
 4m-3a-1,&0\le a<m
 \end{cases}
\]
suffices for a linear \(m\)-nest at their join. For \(a\ge m\) use \(m\) oppositely paired cross edges. Otherwise use \(a\) cross edges from the block vertices farthest from the clique, leaving the remaining \(4(m-a)-1\) block positions between these edges and the clique. That sublist has blue height at most two. One of its two forward levels has at least \(2(m-a)\) vertices and supplies the remaining inner nest. The argument works in either order of the block and clique.

Let \(a_0=s+r-\Delta-3\). If \(a_0\ge m\), both joins use blocks of size \(m\), available since \(|C|\ge2m\). Otherwise \(a_0\le m-1\), and \(|Y|,|Z|\ge a_0\). Their required lengths are bounded by \(4m-3a_0-1\), even if \(a_0\le0\). A prefix and suffix of \(C\) of these lengths can be chosen disjoint whenever
\[
  \Delta+2=|C|\ge 2(4m-3a_0-1),
  \quad\text{equivalently}\quad 6s\ge5\Delta-4m+20 .
\]
Use the prefix with \(Z\) and suffix with \(Y\), whose orders are separated for \(s\ge r\). Since \(\Delta\le4m-3\), this excludes the entire \(p=2,E=1\) subcase at
\[
               b\ge 1+\left\lceil(16m+5)/6\right\rceil .
\]
The hypothesis already gives \(s\ge r\). For any fixed parameters the two previous cut tests remain available as well.
