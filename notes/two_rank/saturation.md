# Exact saturation of both short lists with blue height two

**Signed by Codex, 2026-11-27.** Let $k=2m$, $r=2m-1$, and suppose a coloring on $r(b-1)+2$ vertices avoids red cyclic $NM_{2k}$ and blue cyclic $MP_b$. Along the circle write $u,L,v,M$. Suppose both $[u,v)$ and $(u,v]$ have linear red nesting depth at most $m-1$ and increasing blue path order at most two. Then

$$
 |[u,v)|=|(u,v]|\le 2r-1 .
$$

In particular the short-side deficit $\delta=2r-(|L|+1)$ in the $p=2$ core problem is positive. This applies at both possible excesses and all path orders.

**Proof.** Each rank level on either short list is a red clique of size at most $r$. Suppose its length attains $2r$, so both forward levels and both backward levels have size exactly $r$. Every vertex in such a height-two list is either the source or the sink of a blue edge, never both. Indeed there are $r$ genuine sources (backward rank two) and $r$ genuine sinks (forward rank two). The first vertex is a source and the last a sink.

In the open arc $L$, let $S,T$ be its internal blue sources and sinks. The sources on $[u,v)$ are precisely $\{u\}\cup S$. The sinks on $(u,v]$ are precisely $T\cup\{v\}$. Hence $|S|=|T|=r-1$. They are disjoint and $|L|=2r-1$, leaving a unique internal vertex $w$ with no blue edge inside $L$. In $[u,v)$ it must be a sink and its only possible incoming blue edge is $uw$. In $(u,v]$ it must be a source and its only possible outgoing blue edge is $wv$.

The set $S\cup\{w\}$ is a red clique of size $r$. Suppose its last vertex is $s\in S$. Since $s$ starts a blue edge ending in $L$, the edge $us$ is red by the height bound on $[u,v)$. All $r-1=2m-2$ other vertices of the clique lie strictly between $u$ and $s$, supplying $m-1$ nested red pairs. The additional edge $us$ gives a forbidden linear $m$-nest on $[u,v)$. Hence every $S$ vertex is strictly before $w$. Reversing the argument, if the first vertex of the red clique $T\cup\{w\}$ were $t\in T$, its edge $tv$ would be red and would enclose $r-1$ other clique vertices, a contradiction on $(u,v]$. Thus every $T$ vertex is strictly after $w$.

On the shallow list $[u,v)$ the two forward levels $\{u\}\cup S$ and $\{w\}\cup T$ are full and strictly separated in physical order. The [two-full-level theorem for arbitrary shallow intervals](../split_general.md) excludes them at order $r(b-1)+2$. This proves the result. The source-and-sink ordering argument itself is local and does not invoke gluing.

Combining $\delta\ge1$ with $b\le r(E+1)+1+p-E-\delta$ from the same splitting theorem yields $b\le r+2=2m+1$ at $p=2,E=0$, and $b\le 2r+1=4m-1$ at $p=2,E=1$ in any remaining avoiding configuration.
