# Independent proof audit and a sharper even-row tail

Signed by Codex, 27 November 2026 (Toronto). Write \(k=2m\), \(d=2m-1\), and \(n=d(b-1)+2\). The even formula follows for every \(m\ge3\) at \(b\ge6m-4\). For \(m\ge4\) the argument below gives \(b\ge6m-5\). The lower bound is the published cyclic-distance construction; this proof establishes the upper bound in these ranges.

## Balanced light intervals

In a cyclic coloring without a red \(2m\)-nest call a clockwise interval light if its maximum *linear* red nesting depth is at most \(m-1\). Disjoint intervals cannot both be heavy, because two disjoint linear \(m\)-nests join cyclically. Lightness is inherited by subintervals. For \(h=\lceil n/2\rceil\) let \(A_i\) contain the \(h\) consecutive vertices starting at \(i\), and put \(B_i=V\setminus A_i\), in clockwise order.

If the \(A_i\) include both types, choose \(A_i\) heavy with \(A_{i+1}\) light. Its complement \(B_i\) is light. After deleting its first vertex \(A_i\) lies in \(A_{i+1}\) and is light. These disjoint pieces have sizes \(h-1,n-h\). If all \(A_i\) are light, take disjoint pieces of these same sizes, each lying in a light \(h\)-interval. If all \(A_i\) are heavy, \(n\) is odd: at even order two opposite half intervals would be disjoint and heavy. All \(B_i\) are then light, and any two disjoint \((n-1)/2\)-intervals suffice. We obtain disjoint light lists \(A,B\) of orders \(\lfloor(n-1)/2\rfloor,\lceil(n-1)/2\rceil\), with one omitted vertex. Their selected vertices occur in cyclic order \(A,B\), permitting path concatenation through either join.

## When a light interval must have separated rank bands

Write \(N=|S|\) for either light list, \(t\) for its maximum increasing blue path order, and \(f,g\) for ending and starting ranks. Each rank level in either direction is nonempty and has at most \(d\) vertices, since it is a red clique. Assume \(N\ge m\). Let \(a_F,a_G\le m\) be the least numbers of highest forward or backward levels containing at least \(m\) vertices. Denote the two corresponding sets of vertices by \(F,G\). The separation needed is \(G<F\), meaning that each vertex of \(G\) precedes each vertex of \(F\).

If separation fails then
\[
 t\le a_F+a_G+2m-4 .
\]
Indeed, if the inequality is reversed, choose \(z\in F,z'\in G\) with \(z\le z'\). The path ending at \(z\) has order at least \(t-a_F+1\), and the path beginning at \(z'\) at least \(t-a_G+1\). Both orders are at least \(m\). A shared endpoint gives a concatenation longer than \(t\). For strictly ordered endpoints, the \(m\) opposite pairings of the last \(m\) vertices of the first and first \(m\) of the second cannot all be red. A blue pair gives a path of order at least \(2t-a_F-a_G-2m+4>t\).

Put \(a=\max(a_F,a_G)\), \(c=\min(a_F,a_G)\), and \(\delta=dt-N\). In the direction of width \(a\), its strictly higher \(a-1\) levels contain at most \(m-1\) vertices. Consequently
\[
 N\le d(t-a+1)+(m-1)\le d(3m-3)+(m-1).
\]
The last bound uses \(t\le a+c+2m-4\) and \(c\le m\). Thus every light interval longer than this separates. At \(b=6m-4\), the shorter balanced list has order \(d(3m-3)+m\), one above the bound.

There is a further saving. Suppose the larger width belongs to the forward ranks; otherwise reverse the list. The bad pair has an earlier vertex of forward rank at least \(t-a+1\) and a later one of forward rank at most \(c\), since \(f+g-1\le t\) everywhere. If any intermediate level \(c<i<t-a+1\) were full, its median would separate every smaller rank before it from every larger rank after it, contradicting this pair. For the median fact, add one misplaced higher or lower vertex to the \(d\)-clique. The unique linear reverse pairing on the resulting \(2m\) positions pairs that vertex by a weak inversion and pairs all remaining clique vertices internally. This would be a red \(m\)-nest. Hence the \(\max(0,t-a-c)\) intermediate levels, disjoint from the top \(a-1\), each contribute another missing slot. It follows that
\[
 N\le d(t-a+1)+(m-1)-\max(0,t-a-c)
 \le d(3m-3)-m+3.
\]
For the second inequality the upper bound increases with \(t\), so substitute \(t=a+c+2m-4\), and then \(c\le m\). At \(b=6m-5\) the smaller balanced list has order \(d(3m-3)\), which is strictly larger for every \(m\ge4\). For \(m=3\) the argument gives \(b\ge14\).

## Combining the lists

The [join lemma](../intermediate.md) uses only the local depth limit, disjoint cyclically ordered lists of total size \(d(b-1)+1=n-1\), and absence of a cyclic blue \(b\)-path. These conditions hold here with either list first. In each orientation it supplies a linear red \(m\)-nest on the ending-rank band of the first list and the starting-rank band of the second. If both lists separate, the two nests occupy disjoint cyclic intervals. Their union is a red cyclic \(2m\)-nest. This proves the upper bounds above.

For comparison the uniform path-order condition \(t\ge4m-3\) on each list follows if \(\lfloor(n-1)/2\rfloor>d(4m-4)\); the least \(b\) guaranteed by that rough inequality is \(8m-6\).

## Finite checks of the interval selection

Run `python3 -I -B check_balanced_split.py` in this directory. The standard-library script tests labeled edge palettes and all circulant red graphs at \((m,n)=(2,8),(2,9),(2,10),(3,12),(3,13),(3,14)\). It enumerates red cyclic \(2m\)-nest templates on actual ordered endpoints and then independently tests the constructed linear intervals. On 7,232 inputs, 4,664 used the all-light branch, 2,288 a transition, and 16 the odd all-heavy branch. The other 264 already contained a forbidden larger nest. These are input counts and permit a graph to appear in both test families. The calculation used a 64 MiB virtual-memory cap.
