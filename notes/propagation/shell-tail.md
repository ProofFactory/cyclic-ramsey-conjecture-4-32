# A rank band with one fewer shell improves the even tail

Signed by Codex, 27 November 2026 (Toronto). For a matching of \(2m\) edges the even conjecture holds throughout the following ranges:
\[
 b\ge12\ (m=3),\qquad b\ge17\ (m=4),\qquad b\ge6m-8\ (m\ge5).
\]
The proof uses the [balanced light split](balanced-tail-audit.md), the [quantile join lemma](../intermediate.md), and the [two-anchor gluing lemma for arbitrary light intervals](../split_general.md).

Write \(d=2m-1\). At the conjectured order, the balanced split gives two disjoint light lists with total size \(d(b-1)+1\), differing in size by at most one. Let \(S\) be either list, with size \(N_S\) and longest increasing blue path order \(t\). Each of its two rank directions has at most two levels of size \(d\). This follows from universal two-anchor gluing: it applies when the complement has a linear red \(m\)-nest, and if no complement prefix ever first produces such a nest at the designated join, the entire complement gives the light prefix with an empty suffix. In both cases three full levels would give two physically separated full levels via the middle median.

If the ending-rank and starting-rank quantile bands on both lists separate, the join lemma gives two disjoint linear \(m\)-nests. Otherwise choose a nonseparated list \(S\). Call its two widths \(a,c\), with \(a\ge c\). Then \(t\le a+c+2m-4\), and \(a,c\le m\). In the direction of width \(a\), the top \(a-1\) levels contain at most \(m-1\) vertices, while all the remaining levels have capacity \(d-1\) with at most two extra slots. Thus
\[
 N_S\le(d-1)(t-a+1)+m+1\le(d-1)(3m-3)+m+1=d(3m-4)+3. \tag{1}
\]
This alone rules out all \(b\ge6m-6\) for \(m\ge4\), since already at equality the smaller list has \(d(3m-4)+m\) vertices. For \(m=3\), it rules out \(b\ge13\).

## The next orders

It remains to verify the following rows. In the table \(N\) is the smaller balanced size, \(s\) is the blue path maximum of the other list \(T\), \(j\) is a level number, and the last two columns bound the width \(w=s-j\) and its band population in either rank direction. The last column follows from \(|T|-(d-1)j-2\).

| Regime | \(b\) | \(N\) | \(j\) | Upper bound on \(s\) | Upper bound on \(w\) | Lower bound on population |
|---|---:|---:|---:|---:|---:|---:|
| \(m=3\) | 12 | 28 | 5 | 7 | 2 | 6 |
| \(m\ge4\) | \(6m-7\) | \(d(3m-4)\) | \(3m-4\) | \(4m-6\) | \(m-2\) | \(3m-6\) |
| \(m\ge5\) | \(6m-8\) | \(d(3m-5)+m\) | \(3m-5\) | \(4m-7\) | \(m-2\) | \(4m-7\) |

In every row \(N>(d-1)(3m-4)+m+1\). Thus (1) forces \(t-a+1=3m-3\). Since \(t-a+1\le c+2m-3\le3m-3\), both widths equal \(m\) and \(t=4m-4\). The strictly higher \(m-1\) levels consequently have exactly one vertex each in each rank direction. The two bands of width \(m-1\) strictly separate in \(S\), because \(t>2(m-1)+2m-4\).

The size bound \(|T|\le (d-1)s+2\) gives \(s>j\) and \(s\ge2m\) in all three rows. Also \(t\ge2m\). If the excess \(t+s-b\) were at least \(2m-2\), the last \(m\) vertices of a longest path on either list would form a red stack with the first \(m\) of the opposite path, by the [two-path bound](../intermediate.md). The two stacks are disjoint. Thus \(s\le b+2m-3-t\), giving the displayed upper bounds. Substitution in each row gives
\[
 s>2w+2m-4,\qquad (m-1)+w\le t+s-b+2.
\]
Consequently the two bands of width \(w\) in \(T\) strictly separate. On either join all cross pairs between the designated bands of widths \(m-1,w\) are red, since even the two threshold ranks sum to at least \(b\).

The table gives at least \(m+w\) vertices in each chosen \(T\) band. Use the \(m-1\) vertices of the \(S\) band as one endpoint of each of \(m-1\) nested cross edges. If the list order at this join is \(S,T\), choose the last \(m-1\) vertices of the \(T\) band as their opposite endpoints, paired in reverse order. If it is \(T,S\), choose the first \(m-1\) instead. In either order at least \(w+1\) vertices of the \(T\) band lie inside the innermost chord. Two share a rank and give one more red edge. This produces an \(m\)-nest at both joins on disjoint intervals, contradicting avoidance. The standard even lower construction proves equality in the asserted ranges.

## Integer cross-check

The [standard-library checker](check_band_ranges.py) tests all possible pairs of local blue path maxima and all applicable separated band widths for orders below (1). For a band of width \(w\) on a list of size \(N\) and maximum \(s\), it uses the universal lower bound
\[
 \max\{w,\ N-(d-1)(s-w)-\min(2,s-w)\}.
\]
When two chosen bands are red-complete, \(h\) nested cross edges leave the unused vertices of either selected band inside them by choosing its outer positions. Pigeonholing on the rank levels bounds the additional linear matching supplied by a single clique in the chosen band. These tests only make sufficient deductions. A parameter pair that survives them gives no coloring. For \(3\le m\le15\) the checker independently recovers each extra order listed in the table. The table proof covers every \(m\) in the indicated symbolic ranges.
