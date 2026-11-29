# A feasible all-cuts relaxation for the six-edge matching

**Signed by Codex, 2026-11-27.** For $m=3$, $b=5,\dots,10$, $d=2m-1$, $q=b-1$, and $n=dq+2$, the attached integer arrays satisfy the following necessary conditions on the interval profiles of a hypothetical avoiding coloring. These are countermodels to deductions from the listed numerical conditions alone. The full Ramsey decision requires further information about shared edges or additional constraints.

Use an interval $I(i,l)$ of $l$ consecutive vertices starting at $i$ modulo $n$, in clockwise order. $D(I)$ represents linear red nesting depth and $P(I)$ represents the maximum order of an increasing blue path. The files `all_cuts_models.json.xz` and `all_cuts.py` contain the complete arrays and a direct verifier using the Python standard library. Run `python3 research/even_general/two_rank/all_cuts.py` from the project root. Each row of each stored table contains one digit for every nonempty length in increasing order.

## Conditions verified

1. The empty interval has both values zero. At length one they are $0,1$. At length two $D+P=2$. For all nonempty $I$ of length $l$, $0\le D\le\min(d,\lfloor l/2\rfloor)$, $1\le P\le\min(q,l)$, and some full rotation has $D=d$. The last property follows from the established five-edge matching row.
2. Extension by one vertex at either end increases either statistic by zero or one. If $I$ splits into consecutive intervals $A,B$, then $P(I)\le P(A)+P(B)$. Pairing opposite red nests gives $D(I)+D(I^c)\le d$.
3. Rank capacity gives $l\le(2D+1)P$. A light interval ($D<m$) also satisfies $l\le(d-1)P+\min(2,P)$ by the two-full-level bound.
4. If $D(I)$ exceeds both one-ended deletions, every maximum nest uses both endpoints and pairs them together. Thus $D(I)=1+D(I^\circ)$, with $I^\circ$ the strict interior, and the closed interval in the opposite direction between those endpoints has depth strictly greater than its own interior. This tests a compulsory red chord against both orientations.
5. If $D(I)=D(I^\circ)$ its endpoint chord is compulsory blue. For endpoints of shorter circular distance at most $d$, the verifier takes the union of compulsory blue chords from both possible orientations. At every cyclic start, it computes the maximum path ending at every position using only these chords, and checks that the order is at most $P$ of the prefix through that position. Monotonicity extends this test to the maximum ending anywhere in each interval. Short chords may combine with one another and may run clockwise through their longer side.
6. For every ordered pair of disjoint intervals with $l+r\in\{n-1,n\}$, allowing the unused vertex at either join, let $p,s$ denote their path maxima. The ordinary two-join path argument excludes $\min(p,s)\ge2m$ together with $p+s-b\ge2m-2$, irrespective of depths.
7. For those same pairs with both depths light and $l,r\ge m$, put $A(a)=\max\{a,l-(d-1)(p-a)-\min(2,p-a)\}$ and let $B(c)$ be the analogous expression for $(r,s,c)$. Let $a_0,c_0$ be the least positive widths reaching $A(a_0),B(c_0)\ge m$. The quantile joining argument excludes simultaneous $p>2a_0+2m-4$ and $s>2c_0+2m-4$ (the total length is at least $dq+1$). In addition, for every $1\le a\le p$, $1\le c\le s$ obeying $p>2a+2m-4$, $s>2c+2m-4$ and $a+c\le p+s-b+2$, the reverse red stack with the remaining equal-rank pairs excludes
   \[
   h+\max\left\{\left\lfloor\frac{\lceil(A(a)-h)/a\rceil}{2}\right\rfloor,
              \left\lfloor\frac{\lceil(B(c)-h)/c\rceil}{2}\right\rfloor\right\}\ge m
   \]
   for every $1\le h\le\min(m,A(a),B(c))$. The geometric proofs are in `../split_general.md` and `../propagation/shell-tail.md` (see the manuscript sections on quantile and shell joins).

The verifier covers 7,579 nonempty cyclic intervals. In order $b=5$ through $10$ the compulsory short graphs have 16, 21, 26, 37, 42 and 47 edges. The stored assignments were located by a bounded Boolean feasibility search. Direct verification of a supplied assignment suffices for this feasibility conclusion.

**Path and color information still absent.** The test requires only scalar upper bounds for paths in the compulsory short graph. It does not require $P(I)$ to be attained by an actual path, choose arbitrary edge colors, enforce all consequences of compulsory blue chords of distance greater than $d$, or propagate joined paths through those longer chords. Nor does it maintain actual endpoint reachability, forward/backward rank summaries, the ranks or physical locations of witnesses attaining the scalar maxima, or a single coloring simultaneously realizing all recorded depths and path orders. The pair tests impose the explicit numeric exclusions in items 6–7, without enforcing all shortest-core or exceptional one-gap path constraints.

## A forced transition

In any nonempty light interval of length $2m$, telescope the $m$ concentric odd-distance shells around its middle gap. Their total depth gain is at most $m-1$, so some shell has zero gain and a compulsory blue chord at an odd step $a\le d$. All chords of that same step cannot be blue: $q$ successive steps advance $qa\le qd=n-2$ and give a cyclic blue path of order $b$. Hence some shell of the same distance has positive gain. As its starting index rotates, at least one transition between zero and positive gain occurs. A light length-$2m$ interval exists whenever $n\ge4m$: two disjoint such intervals cannot both have linear depth $m$.

In fact a hypothetical avoiding coloring with $b\ge4$ must contain a blue chord with odd clockwise step at most $d-2$. Otherwise the $m-1$ interior shells of every length-$(d+1)$ window would be red. If its outer $d$-chord were red too, the window would have an $m$-nest, so the windows starting at red $d$-chords must pairwise overlap. Since $n>3d$, their starts fit in a single block $[r,r+d]$. Indeed relative to one start they are in $[-d,d]$, and their extreme representatives cannot differ by more than $d$: a larger difference would be between $d+1$ and $2d<n-d$, giving disjoint windows. Starting at $r+d+1$, the $q$ successive $d$-steps have starting positions $r+d+1,r+2d+1,\ldots,r+qd+1=r+n-1$, all outside this block. They give a blue $b$-vertex path. If there is no red $d$-chord the same path works immediately.

## Smallest scalar witness

For $b=5$, $n=22$, each row below lists the first length attaining red depths $1,2,3,4,5$ and blue orders $2,3,4$ for its clockwise start. Use 23 if never attained. Together with $D(0)=P(0)=0$, $P(1)=1$ and monotonicity these rows specify every entry.

```text
start     red thresholds         blue thresholds
 0         3  5 18 20 21          2 11 15
 1         2  5 18 19 20          3 11 15
 2         3  5 17 18 20          2 11 15
 3         2  4 16 18 21          5 11 15
 4         2  5 15 18 20          4 11 22
 5         2  4 14 18 21          5 11 23
 6         2  5 13 18 21          4 11 23
 7         2  4 12 19 21          5 11 23
 8         2  5 11 18 21          4 15 23
 9         2  4 10 19 21          5 15 23
10         2  5  9 18 21          4 14 23
11         2  4  8 19 21          5 13 23
12         2  5  7 18 21          4 12 22
13         2  5  6 19 21          3 11 21
14         3  4  6 18 21          2 10 20
15         2  4  6 19 21          8  9 19
16         2  4  6 18 20          7  8 18
17         2  4  6 18 22          6  7 17
18         2  4  6 20 22          5  6 16
19         2  4 18 20 22          4  5 15
20         2  5 18 20 22          3  4 15
21         3  5 18 20 22          2  3 15
```

## Recheck with the stronger two-stack separation

**Signed by Codex, 2026-11-27.** In tests 6–7 above, also use the separation criterion of `../propagation/cyclic-separation.md`. For a band of width $w$ on a light list of order $t$ put $f=t-w+1$ and $K(x,B)=\max(0,1+\lfloor(x-B)/2\rfloor)$. The starting and ending bands separate when $f\ge m$, $2f-1>t$ and $K(2f,t+1)+K(2f,b)\ge m$. Test the joined quantiles and all width pairs, using this criterion, at every eligible pair of total lengths $n-1$ and $n$, including both choices for the one unused vertex.

The original ordered-pair violation counts for $b=5,6,7,8,9,10$ were $0,6,0,10,0,94$. The added file `all_cuts_repaired.json.xz` gives replacement arrays at $b=6,8$. They satisfy every earlier condition and remove all strengthened violations. Thus for each $5\le b\le9$ there is a scalar witness even after the stronger relation. At $b=10$ the new separation theorem proves the Ramsey upper bound; the original array fails that test. Run `python3 research/even_general/two_rank/all_cuts_bridge.py` from the project root. It reuses the stand-alone scalar predicate from the signed bridge and independently iterates every physical interval pair.

## The all-distance chord test is exact

**Proposition.** Let $D$ be a nonnegative integer table, monotone under extending either end of an interval, zero on empty and singleton intervals, and at most $d$ on every interval (including each opening through all $n$ points). Call a chord admissible if in *both* closed arcs between its endpoints one has $D(\mathrm{closed})\ge1+D(\mathrm{open})$. Color every admissible chord red and every other chord blue. Its actual linear red depth on every interval $I$ is at most $D(I)$. Consequently, a coloring avoiding red cyclic $(d+1)$-nests and blue cyclic $b$-paths exists if and only if some such table has no cyclic blue $b$-path on its inadmissible chords.

**Proof.** Induct on the number of edges of a red nest in $I$. Take its outer endpoints and their closed subinterval $J\subseteq I$. Every inner edge lies strictly in $J^\circ$. If there are $a$ of them, induction gives $a\le D(J^\circ)$. Since the outer edge is admissible, $a+1\le D(J)\le D(I)$. Any cyclic red nest is linear in an appropriate full opening, so a profile satisfying the all-distance blue-path test yields an actual avoiding coloring. Conversely, taking $D$ to be the actual red-depth table of any avoiding coloring gives an admissible chord for each of its red edges by nesting it around any inner witness in either direction. Its inadmissible edges are therefore a subset of its blue edges, and form no cyclic blue $b$-path. This also shows the canonical admissible-red coloring preserves that actual depth table.

The repaired family and all unchanged original examples have an explicit compulsory blue $b$-path as soon as the numerical criterion uses shortest circular distances up to **six** instead of five. The checker prints an actual path for each. For instance at $b=9$, the path is $(1,7,13,19,25,31,37,38,41)$ on 42 vertices. This explains concretely which omitted edge implications invalidate those particular numeric witnesses at a larger radius.

## Arbitrary gaps and asymmetric bands

**Signed by Codex, 2026-11-27.** The b=8 elementary proof in `eight-sign.md` rules out a real coloring by combining a high path's three separated starting/ending witnesses with the low interval's rank bands. At b=9, even the symmetric shell exclusions over **all** disjoint intervals do not imply infeasibility. The distinct stored b=9 array in `all_cuts_nine_radius6.json.xz` satisfies those symmetric tests for every physical gap, the near-cover quantile tests, and the compulsory-blue path test up to radius six. The direct verifier `all_cuts_any_gap.py` checks 84 compulsory short blue chords; at radius seven its compulsory graph already contains the path $(2,5,6,13,14,21,22,29,32)$. The b=9 theorem instead uses *asymmetric* rank bands and the three-label lemma: its wider band has threshold four and its narrower band threshold five. Thus this formal feasibility observation is consistent with the exact Ramsey equality.
