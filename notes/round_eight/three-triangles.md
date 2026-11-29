# Four disjoint blue triangles in the remaining four-path column

**Signed by Codex, structural verification, 27 November 2026 (Toronto).** Let $k=2m\ge8$. In a coloring of $n=3k-1$ cyclically ordered vertices with no blue cyclic four-path and no red cyclic $k$-nest, there are at least **three vertex-disjoint blue triangles**. For $k\ge10$ the last section raises the minimum to **four**. The earlier [degree and single-triangle argument](../four-path.md) supplies two. The following proof excludes the case of exactly two. It uses no computation.

## The six triangle vertices

Suppose the two triangles have union $T$, and write $U=V\setminus T$, so $|U|=3k-7$. In a blue-four-path-free coloring every vertex belongs to at most one blue triangle. Each $u\in U$ has at most one neighbor in each triangle, and the $e$ blue edges between the triangles form a matching with $e\le3$. Write $d(u)$ for blue degree and put
\[
  \delta_u=2-d_T(u),\qquad h=\sum_{u\in U}\delta_u,\qquad
  x_u=d(u)-k,\qquad L=|\{u\in U:x_u<0\}|.
\]
Each endpoint-sum class contains at most $k-1$ red edges. Hence the mean blue degree is at least $n-1-2(k-1)=k$. The sum of the six triangle degrees is $12+2e+2|U|-h=6k-2+2e-h$. In particular
\[
                 \sum_U x_u\ge h+2-2e. \tag{1}
\]

On a blue edge $uv$ within $U$ the two full neighborhoods are red cliques in disjoint intervals, since neither endpoint is triangular. This is the [separated-neighborhood lemma](../../paper.tex). Consequently $d(u)+d(v)\le2k$, since a larger sum gives $\lfloor d(u)/2\rfloor+\lfloor d(v)/2\rfloor\ge k$. Also the vertices with $x_u\ge0$ are independent in blue since $k$ is even. Sum $x_u+x_v\le0$ over the blue edges internal to $U$. Using $d_U(u)=k-2+x_u+\delta_u$ gives
\[
 0\ge (k-2)\sum_U x_u+\sum_U(x_u^2+\delta_u x_u)
   \ge (k-1)\sum_U x_u+2L-h .
\]
The integer inequality $x^2+\delta x\ge |x|-\delta$ holds for $0\le\delta\le2$; for $x=-y<0$ its difference from the right side is $(y-1)(y-\delta)\ge0$. Also $\sum|x_u|\ge\sum x_u+2L$. Every high vertex of $U$ needs at least $k-2$ internal blue neighbors, all low, whereas each low vertex contributes at most $k-3+\delta_u$ available internal degrees. Together with (1),
\[
 2L\le(k-1)(2e-2)-(k-2)h,\qquad
 (k-2)(3k-7)\le(2k-5)L+h . \tag{2}
\]
If $e\le2$, the first inequality gives $L\le k-1-(k-2)h/2$. At $h=0$ substitution in the second inequality leaves a positive deficit $(k-3)^2$, and increasing $h$ only increases that deficit. Hence $e=3$. If $h\ge2$, the first inequality now gives $L\le k$ at $h=2$ and a further decrease of $(k-2)/2$ per unit increase of $h$. At $h=2$ substitution already leaves deficit $(k-2)(k-6)>0$. Thus $h\le1$.

For any blue triangle an exterior vertex in the gap between two consecutive triangle vertices can be adjacent only to the opposite triangle vertex. An edge to either boundary would give three consecutive blue perimeter edges on the resulting four positions. The three intertriangle edges therefore put exactly one vertex of the second triangle in each gap of the first. Write the six anchors $p_0,\ldots,p_5$ in clockwise order, with indices modulo six. Both alternating triples are blue, the matching consists of the three opposite chords, and the six successive anchor pairs are red.

## Gap counts and the third triangle

Let $G_i=(p_i,p_{i+1})$ and $z_i=|G_i|$. The only possible anchor neighbors of a vertex in $G_i$ are $p_{i+3},p_{i+4}$. As $h\le1$, all but at most one exterior vertex have both these neighbors. Every such fully adjacent vertex in $G_i$ is red to every distinct vertex in $G_{i-1}\cup G_i\cup G_{i+1}$. Indeed the first and last neighbors of $p_{i+3}$, read from that anchor, are $p_{i+5},p_{i+1}$. Every point strictly between them is red to every other blue neighbor of $p_{i+3}$ by the neighbor-span lemma. This covers $G_{i-1},G_i$; using the anchor $p_{i+4}$ covers $G_i,G_{i+1}$. Therefore $G_i\cup G_{i+1}$ is a red clique: each pair includes at least one fully adjacent vertex.

In particular $G_i\cup G_{i+1}$ together with $p_i,p_{i+1}$ is a red clique of size $z_i+z_{i+1}+2$. The anchor pair can instead be $p_{i+1},p_{i+2}$. In either case neither chosen anchor can be blue to the included gap vertices. For a partition of the six gaps into three adjacent pairs, use the first anchor choice to get three cliques in disjoint supporting intervals. Write $s_1,s_2,s_3$ for their gap-pair sums and $a_j=\lfloor(s_j+2)/2\rfloor$ for their linear depths. We have $\sum s_j=6m-7$, and every two $a_j$ sum to at most $2m-1$. For three integers with this pairwise bound the total is at most $3m-2$, by summing the three inequalities. If exactly one of the $s_j$ were odd, their depths would sum to $3m-1$. Hence all three $s_j$ are odd, and $\sum a_j=3m-2$. Each $a_j$ is then at least $m-1$, since the other two sum to at most $2m-1$. The depths are $(m,m-1,m-1)$ in some order, and the gap-pair sums are $(2m-1,2m-3,2m-3)$.

This holds for both partitions into adjacent pairs. The two pairs with large sum must share a gap, since disjoint pairs would give disjoint depth-$m$ cliques. After rotation their common gap is $G_0$. Subtracting the neighboring pair sums yields
\[
 (z_0,\ldots,z_5)=(a+2,b,a,b,a,b),\qquad a+b=2m-3.
\]
If $a>0$ choose the first vertex of each even gap. Otherwise $b>0$ and choose the first vertex of each odd gap. Between the chosen first points of $G_i,G_{i+2}$, the open arc consists of the remainder of $G_i$, $p_{i+1}$, $G_{i+1}$ and $p_{i+2}$. This is a red clique of size $z_i+z_{i+1}+1$. The three open arcs therefore supply red clique depths $m,m-1,m-1$. For every chord of the selected triple one of its sides has depth at least $m$, the other at least $m-1$. Were the chord red, it would combine with nests on the two open sides to give a cyclic $2m$-nest. All three chords must be blue. This is a third blue triangle, disjoint from both anchor triangles, completing the proof.

## Four triangles are necessary when $k\ge10$

The six-anchor argument uses a slightly weaker condition than $h\le1$. Suppose two perfectly matched blue triangles are chosen. Each exterior vertex has one eligible anchor in each triangle, determined by its gap. Suppose each individual anchor misses at most one of its eligible exterior neighbors. Any pair of vertices in $G_i\cup G_{i+1}$ is eligible at the common anchor $p_{i+4}$, so at least one of the pair is its blue neighbor. Both positions lie strictly in its neighbor span, and hence their pair is red. Thus the gap cliques and the rigid profile above apply verbatim.

Such six anchors yield **two** further disjoint blue triangles. If $a,b>0$, apply the first-point construction on both parities. If one is zero, each of the three gaps of the occupied parity has at least two vertices. Use their first points and, separately, their last points. From the last point of $G_i$ to the last point of $G_{i+2}$ the open arc has $z_{i+1}+z_{i+2}+1$ vertices, forming a clique by the same neighboring-gap rule. The other partition of the gap pairs again makes their depths $m,m-1,m-1$.

Suppose now there are exactly three triangles in a counterexample. Let $T$ be their nine vertices, $U$ the other $3k-10$ vertices, and $E$ the total number of blue edges between the three triangle pairs. The bridges between any fixed pair of triangles form a matching of size at most three, so $E\le9$. For $u\in U$ set $\delta_u=3-d_T(u)$ and keep the definitions of $h,x_u,L$ from above. The sum of triangle degrees is $18+2E+3(3k-10)-h=9k-12+2E-h$. Thus $\sum_U x_u\ge h+12-2E$. Every blue edge in $U$ again has nonpositive endpoint $x$-sum, and the high vertices are independent. This time $d_U(u)=k-3+x_u+\delta_u$. For $0\le\delta\le3$ and integer $x$ one has $x^2+\delta x\ge |x|-4\delta/3$. At $x=-1$ the inequality follows directly; for $x=-y$, $y\ge2$, the smallest difference occurs at $\delta=3$ where it is $(y-2)^2$. Consequently
\[
  2L\le(k-2)(2E-12)-(k-10/3)h,\qquad
  (k-3)(3k-10)\le(2k-7)L+h. \tag{3}
\]

For $k\ge10$ this permits only $E=8,h\le1$ or $E=9,h\le3$. Indeed, for $E\le7$ the first inequality bounds $L\le k-2$ at $h=0$. For $E=8,h\ge2$ it bounds $L\le k-1$ at $h=2$ by integrality. For $E=9,h\ge4$ it gives $L\le k$ at $h=4$. Past each of these boundaries the upper bound on $L$ decreases by more than one per unit of $h$, so the right side of the second inequality cannot increase. All three excluded ranges have right side at most $(2k-7)k+4$, less than its required left side by $k^2-12k+26>0$.

If $E=9$, all three triangle pairs have perfect matchings. With $h\le3$, choose two triangles each suffering at most one omission from vertices in $U$: at most one triangle can have two or more omissions. Every exterior vertex of the third triangle is eligible and attached once to each chosen triangle; its eligibility follows from the triangle-gap rule. Thus each of the six chosen anchors misses at most one eligible contact.

If $E=8$, there are two perfect pairs and one pair with just two bridges. Call the latter triangles $A,B$ and the third $C$. Either $A,C$ or $B,C$ can be used. Among vertices of the excluded triangle exactly one eligible attachment to the chosen pair is missing; it is missing at the chosen member of $\{A,B\}$. When $h=1$ and the omission from $U$ is at $A$ or $B$, leave that triangle out. If it is at $C$, the two omissions are at different triangles. Again each individual chosen anchor misses at most one eligible contact. The two further disjoint triangles proved above would now give four, contradicting the supposition of exactly three. This proves the strengthened restriction.
