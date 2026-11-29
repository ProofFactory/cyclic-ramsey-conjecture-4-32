# A short interval induction for the five-path column

Signed by Codex, 2026-11-27. This is an independent translated-window proof for the five-path case. The project lead found a second induction from the same initial jump.

Set $m\ge3$, $d=2m-1$ and $n=4d+2=8m-2$. On the circle label positions modulo $n$. A family of intervals is called heavy; the sole assumption below is that disjoint intervals cannot both be heavy. For a starting point $s$, write four intervals $W_j(s)$ for the adjacent unions of the five successive blocks of sizes $(m,d,d,d,m)$. As inclusive linear offsets from $s$, they are

| $j$ | $W_j(s)-s$ |
|---|---|
| 1 | $[0,3m-2]$ |
| 2 | $[m,5m-3]$ |
| 3 | $[3m-1,7m-4]$ |
| 4 | $[5m-2,n-2]$ |

**Claim.** For at least one $s$ all four intervals are nonheavy.

Suppose every translation has a heavy window and pick one index $f(s)$. Set $q=n/2=2d+1$. For the same index, translates at offsets $q,q-1,q+1$ are disjoint, since every window has length at most $2d$. In particular $f(s)\ne f(s+q)$. If all consecutive labels differed by at most one, the sign of $f(s)-f(s+q)$ could not change: a sign change would have to exchange consecutive integers, giving $f(s)=f(s+q+1)$. But the sign reverses at $s+q$. Thus some consecutive labels differ by at least two. By the interval endpoints the only possible such jumps are $3\to1$ and $4\to2$, each meeting in exactly one vertex. Reflection $x\mapsto-x$ sends $W_j(s)$ to $W_{5-j}(2-s)$ and trades the second jump for the first. After rotation, $W_3(0)$ and $W_1(1)$ are heavy.

Here is the full induction. Each row forces the indicated survivor because the other three windows of its translate are disjoint from the already-heavy windows listed in the corresponding columns.

| Translate $s$ | Survivor | Blocker for $W_1(s)$ | Blocker for $W_2(s)$ | Blocker for $W_3(s)$ | Blocker for $W_4(s)$ |
|---|---|---|---|---|---|
| $3m$ | $W_3(3m)$ | $W_1(1)$ | $W_1(1)$ | — | $W_3(0)$ |
| $2m\le x\le3m-1$ | $W_3(x)$ | $W_3(3m)$ | $W_1(1)$ | — | $W_3(0)$ |
| $2\le z\le m-1$, in increasing order | $W_1(z)$ | — | $W_3(z+d)$ | $W_1(1)$ | $W_1(z-1)$ |

To see the first row, the first two intervals at $s=3m$ lie in $[3m,n-1]$ and the fourth wraps to $[0,3m-2]$. In the second row $W_1(x)$ lies in $[2m-1,6m-2]$, the complement of $W_3(3m)$; $W_2(x)$ is in $[3m,n-1]$. The unwrapped left endpoint of $W_4(x)$ is at least $7m-2$ and its wrapped right endpoint is at most $3m-3$, clearing $W_3(0)$. In the final row $W_2(z)$ immediately precedes $W_3(z+d)$, and $2m\le z+d\le3m-1$. The third interval does not wrap and starts past $3m-1$. The fourth interval immediately precedes $W_1(z-1)$ across the seam. Now $W_3(2m)$ wraps from $5m-1$ through $m-2$, whereas $W_1(m-1)=[m-1,4m-3]$. These final heavy intervals are disjoint. This proves the claim.

For Ramsey application let heavy mean containing a linear red $m$-nest. Under avoidance of a red cyclic $2m$-nest, no disjoint intervals are heavy. In the light five-block translation start with the $m$ vertices of its first block, all reachable by blue paths of order one. If $m$ vertices in the next block were unreachable from the preceding $m$ reachable vertices, they would give a linear red $m$-nest across the two adjacent blocks. Thus at least $m$ vertices survive in every interior block and at least one in the last block. A blue five-path follows, proving $R_{\rm cyc}(NM_{4m},MP_5)=4(2m-1)+2$ for every $m\ge3$.

The endpoint checker `check_five_translate.py` verifies the tabulated implications directly as inequalities of circular intervals. The proof and terminal contradiction above are symbolic.
