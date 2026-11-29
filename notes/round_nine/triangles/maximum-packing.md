# Excluding an arbitrary maximum packing of blue triangles at path order four

Signed by Codex, 2026-11-27 (Toronto). Let $k=2m\ge4$ and $n=3k-1$. A coloring with no cyclic blue $MP_4$ and no cyclic red $k$-nest cannot contain $k-1$ blue triangles. Thus, together with the earlier single-triangle exclusion, any unresolved coloring has between two and $k-2$ vertex-disjoint triangles. The present argument includes nonalternating arrangements.

**Opposite-gap rule.** A vertex strictly between consecutive vertices $a,b$ of a blue triangle, reading around the circle, must be red to both. Otherwise one edge to a boundary and two triangle edges give a cyclic blue four-path. Hence any vertex outside a blue triangle has at most one blue neighbor in it, the opposite vertex. In particular distinct blue triangles are vertex-disjoint.

**Cross-edges.** Between alternating triangles at most three blue edges can occur. Between nonalternating triangles at most one can occur. Here is a six-position check that also proves the latter count. Rotate the merged circle list so a specified triangle $A$ contains position 0 and number its other positions $i,j$. A cross edge requires each endpoint to be the vertex opposite the gap of its triangle containing the other one. For alternating $A=(0,2,4)$ the three opposite pairs meet this test. For the other nine choices of $(i,j)$, the complete lists of mutually eligible pairs are
$$
\begin{array}{c|ccccccccc}
(i,j)&12&13&14&15&23&25&34&35&45\\\hline
\text{pair}&14&14&03&03&25&03&41&52&52 .
\end{array}
$$
The first endpoint of each pair belongs to $A$. The table uses only circular orders; interspersed external vertices have no effect.

**Red transversals.** In a clockwise interval containing a nontriangular vertex $p$, one can find a red clique consisting of $p$ and one representative from every triangle having a vertex in the interval. For labels with occurrences after $p$ choose the first such occurrence; for all remaining labels choose the last before $p$. Each chosen vertex is red to $p$ by the opposite-gap rule. Of two right choices, the earlier one lies in the incident gap of the later one's label. The analogous statement holds on the left by reversal. A left choice has no later occurrence of its label in the interval, so is red to every right choice.

**Counting and separation.** Set $t=k-1$ and suppose $t$ triangles exist. Exactly two vertices $p,q$ are outside them. Let $D$ count unordered pairs of nonalternating triangles. If $e_B$ is the number of blue edges, the above bounds give
$$
e_B\le 3t+3\binom{t}{2}-2D+2t+1 .
$$
The $n$ residue classes of edges with equal endpoint sum modulo $n$ are cyclic nested matchings, each with at most $k-1$ red edges. Hence $e_B\ge nk/2=(3t+2)(t+1)/2$, giving $2D\le t$. Since $t$ is odd, the graph of nonalternating pairs has at most $(t-1)/2$ edges and some triangle $T$ alternates with all the others.

The three half-open circular sectors from each vertex of $T$ up to but excluding the next vertex of $T$ each contain every triangle label. If $p,q$ lie in different sectors, those sectors give disjoint red cliques of order $t+1=k$ by the transversal rule. If $p,q$ lie in one sector, cut that sector between them and cut the circle at the common boundary of the two other sectors. Each resulting interval contains exactly one of $p,q$ and at least one full sector. The same two red cliques result. Each clique has even order $k=2m$ and supplies a red $m$-nest. As the intervals are disjoint the two nests form a cyclic red $k$-nest, a contradiction.

More generally, with $t=k-j$ triangles and $3j-1$ remaining vertices, the latter induce an ordinary triangle-free graph and so have at most $\lfloor(3j-1)^2/4\rfloor$ blue edges. The same counting gives
$$
2D\le t+\left\lfloor(3j^2-4j+1)/4\right\rfloor .
$$
At $j=2$ this bounds $D$ by $t/2$ and still permits a perfect matching of nonalternating pairs.
