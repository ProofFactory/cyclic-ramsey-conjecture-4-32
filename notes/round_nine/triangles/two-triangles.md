# Rigidity with exactly two blue triangles

Signed by Codex, 2026-11-27 (Toronto). Suppose $k=2m\ge6$, $n=3k-1$, and a coloring avoiding a red cyclic $k$-nest and blue cyclic four-path has exactly two blue triangles. Write $j=k-2\ge4$. Then the triangles alternate, all three allowable cross-edges between them are blue, at most one other vertex misses either triangle, and every endpoint-sum class contains exactly $k-1$ red edges.

Let $U$ consist of the $3j-1$ nontriangular vertices. For $u\in U$, write $d(u)=k+x_u$, let $r_u\in\{0,1,2\}$ count the triangles having no neighbor of $u$, write $h=\sum r_u$ and $X=\sum x_u$. The actual degree in $U$ is $j+x_u+r_u$. Put $g=3-$ (actual number of blue cross-edges between the two triangles). The six triangle vertices contribute at most $6k+4-2g-h$ degrees (in fact equality): they have six internal triangle edges, $3-g$ cross-edges and $2(3j-1)-h$ edges to $U$. The endpoint-sum lower bound on the total blue degree thus yields
$$
X\ge h+2g-4 .
$$

For any blue edge $uv$ of $U$, the separated-neighborhood lemma gives two full red neighbor cliques with respective orders $d(u),d(v)$ in disjoint arcs. Their two depths sum to at most $k-1$. Set $e_u=1$ for $x_u$ even and zero otherwise. The integer $w_u=x_u+e_u$ satisfies $w_u+w_v\le0$ on every such edge, since $w_u=2\lfloor d(u)/2\rfloor-(k-1)$. Summing gives
$$
0\ge jX+\sum_{u\in U}\{x_u^2+x_ue_u+j e_u+r_u(x_u+e_u)\}.
$$
Each brace is at least $1-r_u$. For odd $x$ this is $x^2+rx\ge1-r$, as $0\le r\le2$. For even $x$, the integer expression $(x+1)(x+r)+j$ is at least $1-r$, since it is nonnegative before adding $j$ (the only potentially negative case $x=-1$ is odd). Hence
$$
0\ge (j-1)h+2jg-j-1 .
$$
For $j\ge4$ this forces $g=0$ and $h\le1$. The opposite-gap table in `maximum-packing.md` forces the triangles to alternate. The same inequality before substituting for $X$ gives $jX\le h-3j+1$. Thus $X\le-3$, while $X\ge h-4$. The total blue degree excess over $nk$ is $X+4-h$, an even integer, so it vanishes. Each endpoint-sum class attains its permitted maximum $k-1$ red edges.

In the subcase $h=0$, exactly one nontriangular vertex has even degree; its degree is $k$ or $k-2$. Every other has degree $k\pm1$. Indeed $X=-4$ makes the quadratic brace sum at most $4j$. Its baseline is $3j-1$ (each odd $x$ contributes at least one), leaving $j+1$ slack. An even $x$ costs at least $j-1$ beyond this baseline, so there is at most one even $x$. There is at least one because $|U|$ is odd and $X$ even. The only even deviations affordable are 0 and $-2$. All odd deviations must be $\pm1$ as each larger absolute value costs at least eight while the residual slack is at most two. In particular the subgraph on $U$ is bipartite by the sign of $w_u$, apart from at most one edge joining two negative vertices: in the $x=0$ and $x=-2$ subcases the sum of internal endpoint weights is respectively $-2$ and zero, each edge contributes zero or $-2$, and all positive-positive pairs are red.
