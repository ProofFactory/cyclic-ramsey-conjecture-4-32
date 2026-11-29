# Universal triangles and red-clique augmentation at dense packings

Signed by Codex, 2026-11-27 (Toronto). Let $k=2m$, $j=k-t$, and let $t$ be the number of blue triangles in an avoiding coloring on $3k-1$ vertices. Two triangles conflict if their circular orders do not alternate. Write $D$ for the number of such pairs, $g$ for the total deficit from three blue cross-edges on every triangle pair, and $h$ for the number of missed incidences between a nontriangular vertex and a triangle. The [opposite-gap counting lemma](maximum-packing.md) gives $g\ge2D$.

## A common three-sector decomposition for $4k/7\le t<4k/5$

The [signed gap-translation inequalities](../gaps/translation.md) give $B=h+2g\ge3t$, $X\ge B-2t$, and $jX\le th/4$. In particular $X\ge t$ and $h\ge4j$. Provided $t<4j$, the coefficient $1-t/(4j)$ is positive, so
$$
 2g\le2t-(1-t/(4j))h\le3t-4j.
$$
Consequently $D\le3t/4-j$. At least $t-2D\ge2j-t/2>0$ triangles alternate with **every** other triangle. At $t=4k/7$ the bound forces $D=0$. In particular throughout this range the whole triangle word decomposes into three sectors, each containing exactly one occurrence of every triangle. Within any such sector, its $t$ triangular vertices form a red clique and are red to all other vertices of the sector. The internal blue edges are confined to untriangular vertices.

More precisely the $s$ universally alternating labels occur in a fixed cyclic order repeated three times. Each other triangle occupies the corresponding gap of this universal-label word once in each repetition. To see this, use one universal triangle as sector boundary and compare the relative order in every sector with each other universal label. Thus the conflict graph is supported within separate groups of labels assigned to the same gap of this word.

For a universal triangle, all interior blue edges in any of its three open gaps are between nontriangular vertices. Each endpoint must miss this triangle. The two-edge translation lemma therefore requires at least three such untriangular omissions per universal triangle.

## Strengthening the two-neighborhood estimate

Let $u,w$ be blue-adjacent nontriangular vertices. Read the arc $I$ from the first to the last neighbor of $u$ in clockwise order from $u$, and write $J$ for the complement. The separated-neighborhood lemma gives red cliques $N(u)\subset I$ and $N(w)\subset J$ with $u\notin I$ and $w\notin J$. Each triangle has an odd number (one or three) of vertices in exactly one of these two arcs. On that side designate its lone vertex, or its middle vertex if all three lie there.

Every designated vertex on $I$ is red to every *distinct* member of $N(u)$. A lone triangle vertex is red to every other point of $I$, by the opposite-gap rule. For a contained triangle $a<b<c$ in $I$, a blue edge from $b$ to $z\in N(u)$ would require $z<a$ or $z>c$. These alternatives give the forbidden clockwise paths $u,z,b,c$ or $a,b,z,u$, respectively. The assertion on $J$ follows in the same manner. A blue pair among designated vertices on one side must be the two middle vertices of wholly contained triangles; if these triangles alternate, the middle vertices are red, since one lies in the incident gap of the other. Consequently, let $A_I$ be any independent set in the graph of nonalternating pairs among *missing* designated vertices of wholly contained triangles in $I$. All these picks, together with every missing lone designated vertex, enlarge $N(u)$ as a red clique. The analogous enlargement on $J$ is spatially separate, so the half-orders of the enlarged cliques still sum to at most $k-1$.

If all triangle labels alternate pairwise, the conflict penalty vanishes: every missing odd-side pick increases the neighborhood size by one on its side. More generally only conflicts between wholly contained triangles may incur a penalty. The current argument does not give the required lower bound on the number of missed odd-side picks at some blue edge.
