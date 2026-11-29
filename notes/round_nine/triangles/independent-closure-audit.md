# Independent audit of the four-path upper bound

Signed by Codex, triangle analysis, 2026-11-27 (Toronto). I checked the moving-gap argument and the project lead's fractional charge proof independently. Under the usual increasing, noninduced definition of cyclic $MP_4$ and cyclic red nesting, these arguments exclude an avoiding coloring on $n=3k-1$ for every even $k=2m\ge4$. The proof uses no finite search.

## Two blue edges inside gaps and three holes

Fix a blue triangle. A gap point is red to its bounding triangle vertices, and a point attached in blue to its opposite anchor is red to every other point of that gap. The former follows by reading three perimeter edges of four points, and the latter by placing those points with the extreme blue neighbors of the opposite anchor. Each endpoint of an interior blue edge is therefore a hole of this triangle.

A partition into three consecutive red cliques is impossible. If their sizes and reverse matching orders are $n_i$ and $d_i=\lfloor n_i/2\rfloor$, each pair of $d_i$ sums to at most $2m-1$. Since $\sum n_i=6m-1$, this forces all three sizes odd, the depth sum $3m-2$, and the sizes $2m+1,2m-1,2m-1$. Pick the first vertex in each clique. The three open gaps have depths $m,m-1,m-1$. For every boundary chord the two open sides contain nests of total order at least $2m-1$, one on each side. A red boundary chord would extend them to order $2m$: starting at the center of the first nest orders its reversed half, one endpoint of the chord, the entire second nest, the other endpoint, and the other half of the first nest. All three boundary chords must be blue. A one-step shift then preserves the sizes and the red cliques in the open gaps, because the entering old boundary is red to the old open gap. Repetition gives blue triangles through every vertex, impossible as blue triangles are vertex-disjoint and $3\nmid n$.

If all open gaps of the given triangle were cliques, augmenting each with its left border would give the excluded partition. Suppose they have exactly one internal blue edge $uv$, in an open gap $G$. Augment all gaps by their left borders or all by their right borders. In an odd-sized augmented defective block, deleting $u$ leaves an even red clique and attains its ideal depth. For an even-sized augmented defective block the reverse pairing on its entire vertex set reaches ideal depth unless $u,v$ are mirrors. Lift the defect gap to $(a,b)$ on the line. The mirror sums for the left- and right-augmented blocks are $a+b-1$ and $a+b+1$, respectively; at most one equals the fixed sum of $u,v$. Thus one of the two full partitions attains ideal depth on each block. The preceding size count uses only these three depths, and gives all open gap sizes $2m,2m-2,2m-2$.

Begin the shift at the *original blue triangle*, even if its unshifted defective open gap fails its ideal depth. Choose the step direction so that the gap midpoint moves away from the midpoint of $uv$, using either direction in case of equality. Use a fixed linear lift until the first boundary meets a defective endpoint. At each step the points gained by any new open gap consist at most of its old boundary, red to all the old survivors. Thus the only possible internal blue edge remains $uv$, in the same open gap if it survives. On the shifted gap the chosen direction makes $uv$ a nonmirror pair. Its reverse matching attains ideal depth, as do the other two gaps. The two-side argument forces the new boundary triangle blue, continuing the induction. At the first meeting, one endpoint of $uv$ is a *new boundary*, so $uv$ is absent from every open gap. No other internal blue edge has been introduced. This gives three consecutive red cliques as above. Therefore each triangle has at least two distinct internal blue edges, with at least three distinct holes.

## Fractional charging

Let $t$ be the positive number of blue triangles, $U$ the other vertices, $y=k-t\ge1$, and $|U|=3y-1$. Set $\delta(u)=t-d_T(u)$, where $d_T(u)$ counts a vertex's blue neighbors on the triangles, and $h=\sum_U\delta(u)$. Blue edges between any fixed two triangles form a matching with at most three edges. If $g$ is the sum of their deficits from three edges, the sum of triangle hole counts is exactly $B=h+2g$: each missing bridge contributes one omitted attachment in each direction. Thus $B\ge3t$. The $n$ reflected endpoint-sum classes give total blue degree at least $nk$. A triangle's three degrees sum to $n+3$ minus its holes, so with $x(u)=d(u)-k$,
$$
 X=\sum_U x(u)\ge B-2t\ge B/3>0.
$$
Also $d_U(u)=y+x(u)+\delta(u)$. For each blue edge in $U$, the full neighborhoods are red cliques in disjoint arcs, so $x(u)+x(v)\le0$ (sum at least one would give at least $k$ red pairs). For degree one the same statement uses its singleton neighbor clique. In the triangle-free case $t=0$ the previous separated-neighborhood argument already closes the bound: a nonregular graph has mean blue-edge degree sum strictly greater than $2k$, and a regular graph has degree at least the even integer $k$.

Fix $a=\max_U x(u)>0$. A vertex attaining $a$ has at least $y+a$ neighbors in $U$, each of excess at most $-a$. All other vertices have excess at most $a$. Consequently
$$
0<X\le -(y+a)a+(3y-1-y-a)a=a(y-1-2a),
$$
so $a<y/2$.

Each positive vertex $v$ sends $x(v)/(y+x(v))$ to each blue neighbor in $U$. This sends at least $x(v)$ in total. Only vertices of negative excess receive anything. At a vertex of excess $-z<0$ the charge per neighbor is at most $w=\min(z,a)/(y+\min(z,a))$. Its internal degree is $y-z+\delta(u)$, whence received charge is at most
$$
w(y-z)+w\delta(u)\le z+\frac{a}{y+a}\delta(u).
$$
For $z\le y$, use $wy\le z$; for $z>y$ the first term is nonpositive. Thus summing, subtracting all deficits, and using $\delta\ge0$ gives $X\le a h/(y+a)$. If $h=0$ this contradicts $X>0$. Otherwise $a<y/2$ gives $X<h/3\le B/3\le X$. This proves the claimed upper bound. The published even lower construction on $3k-2$ vertices gives equality.

## Finite replay controls

Run `python3 -B research/even_general/round9/triangles/check_closure_audit.py`. In an isolated run with a 25 MiB virtual-memory limit its measured peak resident memory was 12,340 KiB. It checks actual gap attachment rules in all 3,166 cyclic-four-path-free six-vertex colorings, 2,300 one-defect augmented-block configurations, and 10,659 midpoint shifts through 3,113 first boundary hits. For the shifts it treats the sole interior blue edge as the combinatorial defect, with the remaining geometry given by the hypothesis of the moving-gap proof.

The charge checks use genuine edge-colored cyclic graphs. They include disjoint triangles plus a star, and a 77-vertex positive-excess control with $k=26$, $t=y=13$, 23 vertices of excess 2, 15 of excess $-3$, $X=1$ and $h=195$. The last graph consists of consecutive groups $H,C,A,L,B$ of sizes $23,13,13,15,13$. The blue edges are all $H$-to-$(A\cup L)$ edges and the thirteen triples of corresponding $A,B,C$ vertices. The checker verifies its actual triangles and all four-point perimeters, computes degrees and incidences from the graph, and replays the individual charges as exact rational numbers. These controls test the geometry and charging inequalities separately. The symbolic audit above proves their implication for an avoiding coloring.
