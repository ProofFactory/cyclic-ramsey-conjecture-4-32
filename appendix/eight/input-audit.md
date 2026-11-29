# Independent certificate for the 37-vertex upper bound

**Signed by Codex, structural verifier, 27 November 2026 (Toronto).** On 37 cyclically ordered vertices, every red–blue coloring contains a cyclically nested red matching of six edges or a clockwise blue path on eight vertices. The 3,676 input clauses follow from the interval facts below. An ordered reverse-unit-propagation proof with 1,116 additions derives the empty clause, numbered 4,792. The resulting upper bound and the established 36-vertex lower coloring give the exact value 37.

Run `python3 check.py` from this directory, or invoke the script by its path from elsewhere. It uses only the Python standard library. The CNF and LRAT file SHA-256 digests, respectively, are

```
83dcbfdf7e3ec9a8f98fb53e3ce658c76757944e4dc667eee849c9ea22aab83b
4d10d57c632847e7327b3b41becebb02c0b8bdb7ea99bf1f8cdfda49a54937ae
```

## Interpretation and individual interval rules

Assume an avoiding coloring exists. For each clockwise arc with a specified start and size from 1 to 37, read its vertices linearly in that order. Let D denote maximum linear red nesting depth, and P maximum increasing blue path order. The variables denote thresholds of these actual integers. After reserved variable 1, first enumerate D then P. Within each kind loop through starts 0 to 36, lengths 1 to 37, and positive thresholds in increasing order up to the geometric cap, at most 5 for D and 7 for P. Every retained input variable has an assigned meaning.

* 494 D inclusions, 883 P inclusions and 62 P threshold weakenings follow by preserving a witness. The 580 P endpoint-deletion clauses use a contiguous sublist of the original linear arc. A path loses only a prefix and a suffix, altogether at most the number of deleted vertices. Inclusion always respects the particular opening of the larger interval, even for length 37.
* The 158 disjoint-depth clauses forbid two disjoint linear nests of combined order at least six. If their endpoint words are $UU^R,VV^R$ around the circle, starting at $U^R$ gives $(U^RV)(U^RV)^R$.
* For the 89 elementary rank-capacity clauses, vertices with the same forward rank form a red clique. At depth at most $h$, each such class has at most $2h+1$ vertices. Thus a list of path height at most $t$ has at most $(2h+1)t$ vertices. For the 80 additional capacity clauses, the interval has depth at most two. Every rank class has at most five vertices, with at most two classes of size five. This uses the manuscript's full-antichain theorem under the global avoidance assumption at $n=5(8-1)+2=37$. Forward and backward ranks both have this property. The resulting sharper capacity is $4t+\min(2,t)$. [Full-antichain theorem and proof](../../../manuscript/anchor-gluing.tex)
* The 543 unguarded two-path clauses concern disjoint arcs with paths of lengths $p,s\ge6$ and $p+s-4\ge8$. Pair the last three vertices of the first with the first three of the second in reverse order. In the other cyclic direction exchange their roles. A blue pair would join a prefix to a suffix of total order $p+s-2j$, $0\le j<3$. The two red three-nests lie on disjoint arcs.

## The 787 clauses guarded by two depth thresholds

Falsity of a guarded clause would prescribe exact heights $p,s$ on two disjoint depth-at-most-two arcs. Actual heights never exceed seven or the arc length, so a missing next threshold at that cap is legitimate. The verifier checks both exact-height conditions, both guards and disjointness from the decoded literals.

For an arc of height $t$, take the top $w$ ranks in either direction and put $f=t-w+1$. The following finite test ensures every selected backward-rank vertex is before every selected forward-rank vertex. Require $f\ge3$ and $2f-1>t$. If a forward end and backward start coincide, the two witnessing paths of order $f$ join to give $2f-1$ distinct vertices. For a forward end strictly before a backward start, write $P,Q$ for two such paths in order. For $h=0,1,2,3$, test the following proposed three chords individually.

* The $3-h$ chords from $P_{f-j}$ to $Q_{1+j}$ are red when $2f-2j>t$, for $0\le j<3-h$.
* The $h$ chords from $P_{1+j}$ to $Q_{f-j}$ are red when $2f-2j\ge8$, for $0\le j<h$. A blue instance gives a clockwise path starting in $Q$ and continuing into $P$ across the seam.

A passing choice gives a linear red three-nest, since the two groups of positions in each path are disjoint and their partners are reversed. This excludes the wrong order. Smaller bands are subsets of a separated band. The checker takes the widest passing band for each height.

Within that band, list the rank class sizes from highest downward. Every entry is in $1,\ldots,5$, with at most two fives. All levels of a height-$t$ path occur. For a width-$w$ tuple with $u$ entries equal to five, the remaining $k=t-w$ nonempty classes contain at least $k$ and at most $4k+\min(k,2-u)$ vertices. The verifier enumerates all tuples consistent with these bounds and the arc length. A tuple dominates another if it is coordinatewise at least as large. The following test is increasing in every count, so it suffices to test the minimal tuples.

At the join, choose $a,c$ highest separated ranks of the first forward band and the second backward band. If $(p-a+1)+(s-c+1)\ge8$, every cross edge between these bands is red by blue path concatenation. Choose the earliest $j\le3$ vertices on the first side and latest $j$ on the second and pair them in reverse. All unused band vertices are inside the innermost chord. For $j<3$ put $r=2(3-j)$. For counts $c_i$ on either side, at least $\sum_i\max(0,c_i-r+1)$ deletions would be needed to leave all rank classes of size below $r$. If this exceeds $j$, the remaining rank clique supplies the missing $3-j$ nested edges. For $j=3$ nothing further is needed.

For every pair of possible rank populations in every retained guarded clause, some $a,c,j$ pass. The verifier tests both cyclic directions. Within each arc its starting and ending bands are strictly separated, so the two resulting red three-nests have disjoint supporting intervals. The argument covers disjoint intervals of unequal lengths, even with uncovered vertices at either join.

## Logical replay

For each proof line the verifier temporarily assigns every literal of the proposed clause false. It reads the referenced, previously accepted clauses in the prescribed order. Each but the last must have exactly one unassigned literal and all others false. That literal is set true. The last referenced clause must be entirely false. This proves that negating the new clause contradicts earlier clauses and permits the addition. The last accepted line has no literals. This argument uses no clause deletion, RAT additions, external solver, CNF generator or translation of the proof trace.

All 3,676 axioms and all proof additions pass. Only the input and its logical consequences appear in the trace; realizability of arbitrary satisfying interval profiles is unnecessary for this upper bound.
