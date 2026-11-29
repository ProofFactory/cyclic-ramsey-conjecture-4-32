# Translating a blue triangle whose gaps are red cliques

**Signed by Codex, structural verification, 27 November 2026 (Toronto).** Put $k=2m\ge4$ and $n=3k-1$. Suppose a red–blue coloring of the cyclic $n$-set has no cyclic red $k$-nest and no clockwise blue four-path. Then the vertex set cannot be partitioned into three consecutive red cliques. In particular every blue triangle has, in at least one open gap, a blue edge whose endpoints both miss every vertex of the triangle. This eliminates the nearly complete alternating pair from the [six-anchor analysis](../../round8/exact/three-triangles.md) and gives sharper incidence information.

## Translating the partition

Suppose three consecutive nonempty red cliques partition the circle. Write $n_i$ for their sizes, and $d_i=\lfloor n_i/2\rfloor$. Any two clique nests are supported on disjoint arcs and combine cyclically, so $d_i+d_j\le2m-1$. Summation gives $\sum d_i\le3m-2$. Since $\sum n_i=6m-1$, either one or all three sizes are odd. With only one odd size the depth total would be $3m-1$. Thus all three are odd and $\sum d_i=3m-2$. Subtracting the pairwise bound from this equality gives $d_i\ge m-1$ for every $i$. The sizes are therefore $2m+1,2m-1,2m-1$ in some order.

Choose the first point of each clique. The three open arcs they bound are red cliques of sizes $2m,2m-2,2m-2$. A chord of the selected triple has open sides containing a linear $m$-nest and a linear $(m-1)$-nest: one side contains a single open arc, the other contains the remaining two. If the chord were red these two nests and the chord would give a cyclic red $2m$-nest. Hence the selected triple is blue.

For any blue triangle $x,y,z$ in clockwise order, each point $v\in(x,y)$ is red to both $x$ and $y$. Indeed in the cyclic order $x,v,y,z$ the other two boundary edges are blue, so either extra blue boundary edge makes a clockwise four-path. Now shift all three selected points to their immediate clockwise successors. Each open arc loses its first vertex and gains the old right boundary point, which is red to every vertex of that old arc. Thus the three new open arcs are again cliques of the same sizes. Induction forces every translate of the triangle blue.

Distinct blue triangles are vertex-disjoint. To see this, list the neighbors of a common vertex in cyclic order starting just after it. If two neighbors are joined by blue, the other two sides of their blue triangle show that every other neighbor is strictly between them, so they are exactly the first and last neighbors. A vertex can therefore belong to only this triangle. The family of translates covers all $n$ positions, so their distinct triples would partition the vertices into threes, impossible since $n\equiv2\bmod3$.

## Where holes must occur

Call an exterior vertex a hole of a triangle $T$ if it has no blue neighbor in $T$. Any neighbor in $T$ must be the unique anchor opposite its own gap. If a point $x$ in that gap attaches to its opposite anchor $c$, then $x$ is red to every other point $y$ in the same gap. Indeed the two bounding anchors are the first and last neighbors of $c$ in the order from $c$. For $x<y$ in that span, take the four-path through last anchor, $c,x,y$; for $y<x$, reverse the roles of the two extremes to use $y,x,c,$ first anchor. A blue $xy$ is impossible in either order.

The open gaps of a blue triangle, augmented by their left anchors, give three disjoint intervals covering $V$. If each gap were a red clique these would be three red cliques, contrary to the translation proof. Therefore some gap contains a blue edge, and both its endpoints are holes. In particular every triangle has an anchor with at least two missing eligible attachments. The impossibility of a nearly complete six-anchor pair follows from either triangle separately.

Let $t$ be the number of blue triangles, let $U$ be the vertices in none, and say two triangles alternate if their six vertices have cyclic label word $ABABAB$. For a triangle $T$ there are two possibilities.

* If another triangle $S$ does not alternate with $T$, some gap of $T$ contains at least two vertices of $S$. Their blue edge witnesses the required gap; these two vertices of $S$ have no neighbor in $T$. Thus at most one of the three possible intertriangle bridges survives. The same statements hold with $S,T$ reversed.
* If every other triangle alternates with $T$, some gap of $T$ contains a blue edge entirely in $U$. In fact if triangular $x$ in a gap $G$ is blue-adjacent to $y$ in the same gap, its own triangle $S$ must have at least two vertices in $G$. If $y\in S$ this is immediate. Otherwise, were the other two anchors of $S$ outside $G$, the open arc between them avoiding $x$ would lie wholly in the complement of $G$. But this is the only gap of $S$ from which a vertex can attach to $x$.

For the [triangle incidence count](../../round8/lead/triangle-density.md), write $h$ for the total number of missed attachments between $U$ and triangles, $g$ for the total deficit from three bridges between triangle pairs, and $g_{\rm alt}$ for the contribution to $g$ from alternating pairs. If $s$ is the number of triangles incident with some nonalternating pair and $e$ the number of these pairs, then $s\le2e$, $g-g_{\rm alt}\ge2e$, and $h\ge2(t-s)$. Thus
\[
                   h+2g\ \ge\ 2t+2g_{\rm alt}.
\]
In particular the earlier bound $h+2g\le2t-3$ when $k\ge2t^2+t+3$ now contradicts translation, so every remaining counterexample must satisfy $k<2t^2+t+3$. The counting inequality above applies at all $k$.

## One internal blue edge can also be removed

In fact **each blue triangle has at least two distinct internal blue edges among its three open gaps**, and at least three distinct holes. Suppose there is exactly one such edge $uv$, in gap $G$. Each gap augmented by one bounding anchor has a red-complete anchor. Partitioning into blocks using all preceding anchors or all succeeding anchors gives the same size at every gap. If the augmented defective block has odd size, deleting $u$ gives its full ideal depth. If it has even size, its unique full reverse pairing can be blocked only when $u,v$ are paired with each other. The two block choices slide its left and right boundaries by one vertex; the sum of positions of a mirror pair changes by two. Thus at least one of the two partitions attains all three ideal depths. The parity argument above still forces the three open gap sizes $2m,2m-2,2m-2$.

Use coordinates increasing clockwise across $G$. Compare the ordinary midpoint of $uv$ with the midpoint of the two boundary vertices of $G$. Translate the given blue triple in the direction moving the latter midpoint away from the former; on equality either direction works. Following a clockwise step, each new open arc consists of its old vertices except the first, together with the old right boundary. For a counterclockwise step interchange left and right. Since the old triple is blue, its entering boundary is red to the old interior. The only possible internal blue edge of the new arcs is therefore the old pair $uv$, if both remain inside. As long as they do, the midpoint of the moving gap is strictly farther from the fixed midpoint of $uv$. In particular $uv$ is not a mirror pair of the even open arc. Each open arc thus contains a full reverse red matching of its ideal depth. Those three depths $m,m-1,m-1$ force the new triple blue by the same two-open-sides argument. The original cyclic ordering can be lifted to one linear coordinate for this comparison until a boundary first reaches $u$ or $v$. When it reaches that endpoint, the sole defective pair has left the open arcs, giving a blue triangle with three clique gaps, already impossible. This proves the asserted lower bound of two internal edges.

### Consequences for triangle density

Write $y=k-t$, $x(u)=d_B(u)-k$, $\delta(u)=t-d_T(u)$ for $u\in U$, and $B=h+2g$ for total triangle omissions as in the earlier incidence count. Counting at least three distinct holes per triangle gives $B\ge3t$. The earlier degree sum then gives $X=\sum_U x(u)\ge B-2t\ge B/3$. On every blue $U$-edge the endpoint $x$-sum is nonpositive, and $d_U(u)=y+x(u)+\delta(u)$. Hence
\[
 0\ge yX+\sum_U(x(u)^2+\delta(u)x(u))
   \ge yX-\tfrac14\sum_U\delta(u)^2
   \ge yX-\tfrac14 tB,
\]
using $0\le\delta(u)\le t$ and $\sum_U\delta(u)=h\le B$. Thus $y\le3t/4$, equivalently **$t\ge4k/7$** when $t>0$.

There is also an upper restriction. If $L$ vertices of $U$ have $x<0$, then each vertex with $x\ge0$ can have only low neighbors in $U$ and at most $t$ neighbors among the triangle vertices. Thus $x\le L-y$ at each high vertex. With $s=L-y$ and $|U|=3y-1$,
\[
       t\le X\le (2y-1-s)s-(y+s)
       \le(y-1)^2-y .
\]
These estimates constrain both the number of triangles and the number of vertices outside them.

## An odd blue chord on either side of a gap center

Measure positions in each open gap $(a,b)$ in increasing integer clockwise coordinates, lifting past the cyclic seam as needed. Its center is $(a+b)/2$. In every blue triangle some gap contains a blue edge of odd linear length whose midpoint lies strictly to the right of that gap center. Some gap, possibly the same one, contains a blue edge of odd length whose midpoint lies strictly to the left of its gap center.

To prove the right-hand assertion, suppose no such edge exists in any gap. Partition into the blocks $(a,b]$ over the three gaps. In each block, if its order is odd, discard its leftmost position; then take all the reverse pairs. They have odd linear length and a common midpoint $(a+b)/2+1/2$ if the original block size was even, or $(a+b)/2+1$ if it was odd. All internal pairs are red by the supposition, and an edge to $b$ is red by the triangle rule. This gives the ideal block depths, hence the same parity argument forces open gap sizes $2m,2m-2,2m-2$.

Translate the triangle clockwise as above, always by one vertex. Each still-internal blue edge in a new gap belonged to the preceding copy of **that same gap**, because the incoming right boundary is red-complete to the old gap. Such an edge retains its original linear length and coordinates until an endpoint exits; it can never re-enter a later gap as a new internal blue edge. At step $s\ge1$ the gap's reverse pairs have odd length and common midpoint $(a+b)/2+s$. All are red by the original supposition. Thus the new triple is blue, and induction forces every translate blue. Reversing the circular order proves the left-hand assertion.

If a triangle has exactly three holes, all three must lie in a single gap. The positive- and negative-direction blue edges there are distinct and odd, hence share an endpoint. In particular the two other holes have equal parity in the coordinates of this gap. These conditions are stronger than the raw three-omission count. A hole from another triangle that alternates with the original triangle cannot participate in either edge, by the opposite-gap argument above. Consequently at a triangle with three holes each of them belongs either to $U$ or to one nonalternating partner. There is at most one such partner because each costs at least two omissions.

If none of these three holes is in $U$, they are exactly the three vertices of one nonalternating triangle $S$, all inside one gap of the original triangle $T$. In particular there is no intertriangle bridge. In the linear order on that gap write $S=(s_1,s_2,s_3)$. Each other vertex of this gap attaches to the opposite $T$ anchor and is therefore red to every $s_i$. Every vertex outside the gap that is not in $T$ lies in the same open gap of $S$ opposite $s_2$, so can attach only to $s_2$. Thus $d(s_1)=d(s_3)=2$. The other anchor $s_2$ has degree at most $2k$: deleting one of its blue neighbors leaves a red clique, whereas an entirely red $2k$-set would contain a cyclic $k$-nest. It follows that $S$ itself misses at least $n+3-(2k+4)=k-2$ eligible contacts. A three-hole triangle whose holes are all triangular can therefore only occur alongside a very deficient partner.
