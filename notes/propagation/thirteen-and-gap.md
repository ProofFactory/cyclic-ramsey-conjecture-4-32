# The order-thirteen cell and a limitation of separated rank bands

Signed by Codex, 2026-11-27. At $m=4$, $b=13$, the lower bound is 86. The balanced split gives two light lists of sizes 42 and 43 in any proposed avoiding coloring of that order. On either list there are four starts of seven-paths before four ends of seven-paths. If the list contains a ten-path, take its first and last four vertices. Otherwise its largest blue path has order $7\le t\le9$. In either rank direction at most $6\cdot6+2=38$ vertices have rank below seven. The two bands above this cutoff separate because $7+7-1>t$ and $K(14,t+1)+K(14,13)\ge3+1=4$. Thus the designated four ends of either list are completely red to the four starts of the other. The two disjoint red four-nests give the upper bound. Together with the previous tail, this proves $R_{\rm cyc}(NM_{16},MP_b)=7(b-1)+2$ for every $b\ge13$.

## The gap $b=6m-13$

Fix $m\ge8$, $b=6m-13$, $n=(2m-1)(b-1)+2$ and $L=(n-2)/2=6m^2-17m+7$. In the moving-window three-label argument let the high label begin at the universal two-long-path threshold $q=4m-7$. The scalar symmetric and asymmetric rank-band tests leave an obstruction to the low-low exclusion, both lists having order $L$ and maximum $t=4m-8$. The following proves the assertion for arbitrary separated directional widths and a single inner rank class at each cross-shell. Shortening the two lists weakens each population bound.

Write $V(w)=\max\{w,L-(2m-2)(t-w)-\min(2,t-w)\}$. Two locally separated bands of widths $a,c$ must have $a+c\le2m-3$ for the stated two-stack separator to apply. At $a+c=2m-2$ their threshold sum is $6m-12$, and the two guaranteed stack orders are $m-2$ and 1. Larger width sums weaken them. For $w\le m-2$ the guaranteed population $V(w)$ is just $w$. Therefore a join where both bands have widths at most $m-2$ cannot reach depth $m$ by cross-shells and an equal-rank inner stack. After $h$ cross chords the remaining guarantee in either band is at most one vertex per level and cannot supply an inner edge.

Each successful join consequently needs a wide band of width $W=m-1+x$, $x\ge0$. At most one wide band belongs to either list. To obtain two successful joins each has to pair one wide band with the other list's narrow band. On list $i$ the other width is at most $m-2-x_i$. Choose the join whose wide band has $x=x_i\le x_j$. In any chosen $h$-shell one has $h\le m-2-x_j\le m-2-x$. In the wide band,
$$
 A=V(W)=3m-9+(2m-2)x.
$$
(The bound on the sum of the two widths implies $W\le2m-4$, so $t-W\ge2$.) Its residual clique guarantees only
$\lfloor\lceil(A-h)/W\rceil/2\rfloor$ pairs. For every admissible $h$,
$$
 A-h\le(2(m-h)-1)W .
$$
The right minus the left is smallest at the largest $h$. At $h=m-2-x$ it equals $m+4+2x+2x^2>0$. Thus the clique guarantees at most $m-h-1$ pairs. The narrow band cannot supply an inner pair. This proves the asserted limitation of the arithmetic test. It is a profile obstruction only and makes no claim that a coloring realizes these populations.

## Forced blue chords at the exact separator deficit

At $t=4m-8$ and $F=3m-6$, let $P_1<\cdots<P_F<Q_1<\cdots<Q_F$ be blue paths within a light list. The red inner chords $P_{F-i}Q_{i+1}$ for $0\le i\le m-3$, together with the red outer chord $P_1Q_F$, give an $(m-1)$-nest. The next inner chord $P_{F-m+2}Q_{m-1}$ and the next outer chord $P_2Q_{F-1}$ each separately extend this nest if red; their indices are distinct from the existing endpoints. Thus both are blue. In particular the cyclic path $Q_1,\ldots,Q_{F-1},P_2,\ldots,P_F$ has $2F-2=b-1$ vertices and its unused clockwise continuation arc goes from $P_F$ to $Q_1$. Every vertex strictly on that arc is red-adjacent to both $P_F$ and $Q_1$, since a blue edge would extend this path to order $b$. The endpoints of the blue chord $P_2Q_{F-1}$ also cannot have a common blue neighbor in any disjoint interval: such a vertex would replace that chord in the displayed path and give order $b$.

## Selecting witnesses within the bands resolves the deficit

Write $e_1<\cdots<e_A$ for ends of $F$-paths and $s_1<\cdots<s_B$ for starts. If the first $m$ starts fail to precede the last $m$ ends, then $e_{A-m+1}<s_m$; equality would give a blue path of order $2F-1>t$. Here $A,B\ge3m-9\ge m+1$. The outermost choice $e_1,s_B$ yields the $(m-1)$-nest just described, whose innermost red chord is $e_1s_B$. The further edge $e_{A-m+1}s_m$ lies strictly inside it and is forced red by the same local path concatenation. This gives depth $m$. The same reasoning with several inner edges gives the general theorem in `trimmed-bands.md`.
