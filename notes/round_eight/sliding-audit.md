# Independent audit of the sliding-block arguments

**Signed by Codex, 2026-11-28.** These arguments use only the linear nesting depth of an interval and the fact that two disjoint red linear $m$-nests combine into a red cyclic $2m$-nest.

For odd $b=2t+1\ge7$, let $d=2m-1$, $n=2dt+2$, $S=d(t-1)+m$ and $H=dt+m$. A shallow list of length $d(r-1)+m$ supplies $m$ starts of $r$-paths in its first $d$ places and $m$ ends in its last $d$ places. Its suffix past the first $d$ positions has at least $m$ vertices of backward rank $\ge r-1$, since at most $(r-2)d$ have lower rank. An $m$-set of vertices among the first $d$ failing to start an $r$-path would give red edges to all those later $m$ vertices. Reverse the ordering for ends. Both $S$ and $H$ have disjoint first and last $d$ positions. If all $H$-windows are shallow, any two disjoint $H,S$ windows are shallow. In the mixed case take a heavy $H$-window followed by a light one. The complement of the heavy window is a shallow $(S+1)$-window; deleting its first point leaves $S$ disjoint from the light $H$-window. The two selected ranks are $t+1$ and $t$, giving the two red $m$-nests.

If all $H$-windows are heavy, every $(S+1)$-window is light, hence every $2d$-window is light. Partition $n-1$ consecutive positions into $b$ successive blocks of sizes $m,d,\ldots,d,m$. Start with all $m$ positions of the first block. At each internal block at most $m-1$ vertices can be missed by forward blue edges from the preceding $m$ reachable endpoints, since otherwise the two sets give a red $m$-nest within a union of length at most $2d$. Thus $m$ reachable vertices persist. At least one member of the final $m$-block is reached, giving a blue $b$-path.

For $b=5$, the project lead's proof uses $n=8m-2$, $c=3m-1$, short windows $A_x=[x,x+c-1]$, and long windows $H_x=[x,x+2d-1]$, with cyclic endpoints. Absence of a blue five-path forces a heavy window in every row
\[
 A_s,\quad H_{s+m},\quad H_{s+m+d},\quad A_{s+m+2d}.
\]
Successive rows shifted by one have disjoint windows whenever the later chosen index increases by at least two or moves by three in either direction. A decrease of two makes exactly one shared endpoint, between a short and a long window. Without such a pair, selected indices change by at most one. Equal indices at shifts $n/2,n/2\pm1$ correspond to disjoint windows, since the maximum window length is $n/2-1$. The sliding-sign argument, valid for any integer labels with unit steps, then gives a contradiction. A touching heavy pair therefore exists; by reflection and rotation its short member ends at zero and its long member begins at zero. The former is $A_{5m}$, since $n-c+1=5m$.

Each tested forcing row leaves a single possibility. In the following table the references for the other three locations are in their order from left to right; each rejected window is disjoint from the known heavy reference.

| Shift $s$ | Forced heavy window | Disjoint heavy references for the other three |
|---|---|---|
| $1$ | $H_{3m}$ | $A_{5m}, A_{5m}, H_0$ |
| $1-m$ | $H_{2m}$ | $H_{3m}, A_{5m}, H_0$ |
| $6m$ | $A_{3m}$ | $H_{2m}, H_{3m}, A_{5m}$ |

Now $A_x,A_j$ are heavy for $x=3m$, $j=5m$. While $d-1\le\delta=j-x\le c-1$, take the row $s=x+c$. Its first two arcs $A_{x+c}$ and $H_{x+2d+1}$ miss $A_x$. Its third arc $H_{x-d-1}$ ends at $x+d-2$; $A_j$ starts at $x+\delta\ge x+d-1$ and ends at most $x+2c-1=x+6m-3$ before the next lift of this third arc at $x+3d+1=x+6m-2$. Hence only the fourth member $A_{x-1}$ can be heavy. The initial $\delta=2m$ meets the bounds for every $m\ge2$. Iteration gives $\delta=c$, where the two short windows are disjoint. This excludes every $b=5$ counterexample with even matching size $2m$.

The foregoing argument gives no $b=4$ upper bound. The proof checks the source theorem's inclusive endpoints; the one uncovered point in each block translation is essential to the shifts used here.

The signed date above is UTC. This review was received on 27 November in Toronto.
