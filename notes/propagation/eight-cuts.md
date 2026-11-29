# Near-total interval profiles at matching size six and path order eight

Signed by Codex, 2026-11-27. Write $I_i^l=(i,i+1,\ldots,i+l-1)$ on the clockwise circle of 37 vertices, with labels in $\mathbb Z/37$. Its maximum linear red nesting depth is $D$ and its maximum blue increasing path order is $P$. It is light if $D\le2$.

## A realized residual for near-total pairs

The pair tests in `check_two_stacks.py` on **every pair of disjoint light intervals covering 36 or 37 vertices simultaneously** admit the following actual coloring. For a clockwise step $s$ between 1 and 18, color $i(i+s)$ red in exactly the following cases.

| Step | Red starts |
|---|---|
| 1 or 2 | All |
| 3 | $16,17,\ldots,36$ |
| 4 | 1 |
| 17 | 10 |
| 18 | All except 28 |

The maximum cyclic red nesting depth is five. Its maximum blue path order is eleven. One blue eight-path is $0,4,8,12,16,20,24,28$. Among 18-intervals only $I_{10}^{18}$ is heavy. Light starts $11,\ldots,28$ have path order five. The other light 18-intervals have order six. Of the 19-intervals only starts 1 and 28 are light, each with path order six. All 17-intervals are light and all 20-intervals are heavy.

For each length pair $a\le b$ count an ordered placement by its first start and the number of unused vertices up to the second start. The 75 near-total light placements are 70 of orders $(18,18)$, four of orders $(17,19)$, and one of orders $(18,19)$. All pass the near-total scalar tests. In particular there is a genuine adjacent light $(18,19)$ pair of respective maxima $(5,6)$. Here a heavy 18-interval breaks the proposed alternating cycle of 18-intervals.

`python3 -B research/even_general/propagation/check_eight_cuts.py` reconstructs all 666 colors, computes exact path orders by the longest-path recurrence, and computes nesting depths by omitting an extreme vertex or pairing the two ends of a list. It checks all cyclic starts and tests the near-total residuals against `check_two_stacks.py`.

## A shorter cut forces a heavy 17-interval

Suppose a coloring avoids both targets. Any two disjoint intervals with path order at least six contradict avoidance. Take a six-path in each. The three outer-to-inner pairings at either join are red, since a blue joining edge gives at least $6+6-4=8$ clockwise blue vertices. The resulting red three-nests lie in disjoint arcs and combine.

Two disjoint light intervals of size at least 17 and maximum blue path orders at most five also contradict avoidance. Each maximum $t$ is four or five, since every level has size at most five. In either rank direction the levels at least four contain at least $17-4\cdot3-2=3$ vertices, by the bound of two full levels in a light list. All starting-band vertices precede all ending-band vertices. Indeed a coincident endpoint of two four-paths would give a seven-path in the list. At a strict inversion the two four-paths force at least $K(8,t+1)+K(8,8)\ge2+1=3$ nested red chords. Across either join each of the threshold-four pairs is red since $4+4=8$. Using three vertices per band gives two disjoint red three-nests. No lower bound on the union size enters this argument.

If every 17-interval were light, label it by whether $P\le5$ or $P\ge6$. Two disjoint 17-intervals would require opposite labels. The disjoint intervals with successive starts $0,17,34,\ldots$ form an odd cycle of length 37. Hence there is a heavy 17-interval. Its disjoint complementary 20-interval is light. In the explicit coloring above all 17-intervals are light. The additional short cut test fails on 60 low-low placements of shape $(17,17)$ and 21 of shape $(17,18)$.

The explicit coloring is a counterexample to the suggested near-total **light-pair** propagation alone. Its blue eight-path shows why it is no counterexample to the Ramsey equality. The unconditional high-high path exclusion also applies to heavy intervals.

## A direct balanced proof and a sliding-cut proof

For the upper bound on 37 vertices, the moving cut is unnecessary once the ordered ends of a fixed path are used. In a light list of length at least 17, one can find three starts of four-paths that precede three ends of four-paths. For $P\le5$ use the separated rank bands above. For $P\ge6$ choose the first three and last three vertices of a six-path. The two balanced light lists each have order 18. At both joins all cross-edges are red since $4+4=8$. This supplies two disjoint red three-nests, a cyclic six-nest. Thus the lower coloring on 36 vertices is sharp.

There is a separate sliding-cut argument. On a 17-list use the labels $-1$ for heavy, $1$ for light and $P\ge6$, and $0$ otherwise. Disjoint lists have distinct labels. A 19-list $J$ disjoint from an interval with a six-path must be heavy. Indeed, if light, its maximum must be five by capacity and the prohibition on disjoint six-paths. There are at least $19-4\cdot3-2=5$ threshold-four vertices in both directions, on just two levels and with the starting band preceding the ending band. Against each end of a six-path take two reverse-paired outer chords. The unused three vertices of the appropriate band lie inside those chords and contain an equal-rank pair. This gives disjoint three-nests again. Now two geometrically adjacent 17-lists cannot have labels $-1,1$ in either order, since their common disjoint 19-list would have to be simultaneously light and heavy.

In general write $x_i\in\{-1,0,1\}$ for the label of an $L$-interval in a circle of size $n\ge2L+1$. Suppose that disjoint intervals have distinct labels and adjacent starts differ by at most one. The difference $x_i-x_{i+L}$ is nonzero. To change sign in one step the two unit-step integer labels would have to exchange two consecutive values, forcing $x_i=x_{i+L+1}$. These intervals too are disjoint. Thus the difference has constant sign, contradicting its zero sum over $i$. At $L=17$ this gives the second proof.

Both proofs give $R_{\rm cyc}(NM_{12},MP_8)=37$. The realized near-total residual tests actual path *maxima* but misses the simultaneous first and last three vertices on the same six-path.
