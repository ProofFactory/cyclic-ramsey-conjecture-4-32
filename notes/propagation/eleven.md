# Adjacent half cuts give the eleven-vertex path

Signed by Codex, 27 November 2026 (Toronto). The next even matching entry is
\[
 R_{\mathrm{cyc}}(NM_{12},MP_{11})=52.
\]
The [shell theorem](shell-tail.md) already proves this row for all \(b\ge12\), so its proved tail now begins at \(b=11\). The lower coloring on 51 vertices is Proposition 3.9 of Kucheriya--Petr--Yan. For the upper bound, suppose that a red/blue coloring of the 52-cycle's complete graph avoids both targets. Call an interval light if its red linear nesting depth is at most two.

**Only one pair of local maxima.** Suppose two disjoint light intervals have respective sizes 25 and 26. Their clockwise lists omit one vertex, so the join theorem applies in both orientations. Let \(p,s\) be their respective linear blue path maxima. We claim \((p,s)=(6,8)\).

In either direction at most two rank levels of either interval have size five, while every other level has at most four vertices by the [two-anchor lemma](../split_general.md). Consequently each maximum is at least six. If \(p+s\ge15\), the excess is at least four. The two paths each have at least six vertices. At each join, reverse-pair the last three vertices of one path with the first three of the other. Every pair is red since a blue pair would concatenate at least \(p+s-4\ge11\) vertices. The two disjoint three-nests contradict avoidance. Hence \(p+s\le14\).

For a list of size at least 25 and maximum \(t\in\{6,7,8\}\), its highest \(t-5\) levels in either direction have at least three vertices: the five remaining levels have total size at most 22. At \(t=6,7\), these starting and ending bands separate by \(t>2(t-5)+2\). Thus when both maxima are at most seven, the [join lemma](../intermediate.md) supplies two disjoint linear three-nests. The only possibilities left are a six and an eight.

If the 26-interval has maximum six, its top level has at least four vertices in each direction. Take the top two levels on the 25-interval of maximum eight. They contain at least two vertices, and the two directions separate since \(8>2\cdot2+2\). The 26-interval's top starting and ending levels likewise separate. At either join the threshold rank sum is \(7+6\ge11\), so all cross-edges are red. Use two of the 25-interval vertices as one end of two nested cross-edges. In the four-vertex or larger opposite clique use its outermost two vertices on that side, leaving a red clique edge within the innermost chord. This gives a three-nest at each join on disjoint intervals. Thus the 26-interval must have maximum eight and the 25-interval maximum six, proving the claim.

**Sliding half intervals.** Two light 26-intervals that overlap in just one common endpoint are impossible. Delete that endpoint from the first interval; the resulting disjoint \((25,26)\) lists force the second interval to have maximum eight. Deleting the shared endpoint from the second instead forces its shortened maximum to equal six. Removing an extreme vertex from a linear list lowers its longest forward blue path order by at most one, since a path using the extreme vertex can drop that endpoint. This is a contradiction.

Index half intervals \(A_i=[i,i+25]\) modulo 52. Opposite half intervals cannot both be heavy, since two linear red three-nests on disjoint arcs combine to give a cyclic red six-nest. If every half interval is light, \(A_0,A_{25}\) contradict the preceding paragraph. Otherwise some half is heavy, and its complement is light. Find a transition \(A_i\) heavy, \(A_{i+1}\) light around the cyclic list. The complement \(A_{i+26}\) of the heavy half is light. It shares just vertex \(i+26\) with \(A_{i+1}\), again a contradiction. This proves the upper bound.
