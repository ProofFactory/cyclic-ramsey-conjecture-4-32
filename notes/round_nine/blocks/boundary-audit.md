# Analytic small-matching boundary audit

**Signed by Codex, 2026-11-28 UTC.** The Round 8 even-matching proofs at path orders at least five continue verbatim to $m=2$, or $k=4$ matching edges. Together with the Round 9 four-path theorem and the published three-path endpoint, the four-edge matching row has a wholly analytic proof. The two-edge matching row is elementary as well.

## Four-edge matching, path order five

Set $m=2,d=3,c=5,n=14$. Write $A_i=[i,i+4]$, $H_i=[i,i+5]$ modulo 14. The five block sizes $(2,3,3,3,2)$ use thirteen successive points, so their four adjacent unions in a row are $A_s,H_{s+2},H_{s+5},A_{s+8}$. In the absence of a blue five-path at least one must contain a linear red two-nest: two reachable points reach at least two of each internal three-block and at least one of the final two-block, unless a red two-nest occurs. Disjoint heavy windows would combine to a cyclic red four-nest.

Choose any heavy index $f(s)\in\{1,2,3,4\}$ in each row. Same-index windows at shifts $6,7,8$ are disjoint since all have length at most six on the 14-cycle. If neighboring labels changed by at most one, $f(s)-f(s+7)$, $f(s)-f(s+8)$ and $f(s+1)-f(s+8)$ would have the same nonzero sign. Iteration makes the first differences all have one sign, contradicting their zero sum. Compare rows $s=0$ and $s=1$. The former has intervals $[0,4],[2,7],[5,10],[8,12]$; the latter $[1,5],[3,8],[6,11],[9,13]$. The only intersecting cross-row pair with index change of magnitude at least two is the drop $3\to1$ (shared vertex five) or $4\to2$ (shared vertex eight). Translation and reflection put the short interval ending at zero and the long interval beginning there, hence $A_{10},H_0$ are heavy.

These are all the rows needed for this parameter. In the last column each reference is disjoint from the corresponding rejected arc, in order.

| Row start | Four choices | Forced | References ruling out the rest |
|---|---|---|---|
| 1 | $A_1,H_3,H_6,A_9$ | $H_6$ | $A_{10},A_{10},H_0$ |
| 13 | $A_{13},H_1,H_4,A_7$ | $H_4$ | $H_6,A_{10},H_0$ |
| 12 | $A_{12},H_0,H_3,A_6$ | $A_6$ | $H_4,H_6,A_{10}$ |
| 11 | $A_{11},H_{13},H_2,A_5$ | $A_5$ | $A_6,A_6,A_{10}$ |

The last row is exactly the general induction at $x=6,j=10,\delta=4=c-1$. Now $A_5=[5,9]$ is disjoint from $A_{10}=[10,0]$, a contradiction.

## Four-edge matching, longer paths

For even $b=2F\ge6$, the host order is $6F-1$. The balanced shallow-interval lemma, which uses only the incompatibility of two disjoint heavy intervals, gives two disjoint lists of $3F-1=3(F-1)+2$ vertices. In each the first three positions include two starts of $F$-paths: the remaining suffix contains two starts of $(F-1)$-paths since at most $3(F-2)$ vertices have smaller starting rank. Two nonstarting prefix points would give a red two-nest with two such suffix points. Reversal gives two ends among the last three positions. The first and last triples are disjoint already at $F=3$. At each join the two-by-two cross pairs are red since $F+F=b$; the two reverse-paired two-nests combine.

For odd $b=2t+1\ge7$ the order is $6t+2$. The sizes $S=3t-1$ and $H=3t+2$ sum to $n-1$. They supply path orders $t,t+1$ by the preceding rank argument. Both lists have disjoint first and last triples, already at $S=8$ for $t=3$. If all $H$-windows are shallow, take any disjoint $H,S$ windows. In the mixed case take a heavy $H$-window and its light one-step successor, and remove the first position of the old complementary $(S+1)$-window. This leaves the disjoint shallow $H,S$ needed for the two joins. If all $H$-windows are heavy then all $(S+1)$-windows are shallow and $S+1\ge6$. The blocks $(2,3,\ldots,3,2)$ use $n-1$ positions, and their successive unions have length at most six. The same two-endpoint propagation as above forces a blue $b$-path. The existing even lower construction gives $3(b-1)+2=3b-1$ in every case.

## Two-edge matching

Let $k=2$, $b\ge3$, and $n=b+1$. Two vertex-disjoint red boundary sides of the $n$-gon form a cyclic red two-nest. Thus any red boundary sides are pairwise incident. In a cycle of length at least four, these sides share one vertex if present: once two adjacent sides are selected, any third side meeting both must contain their shared vertex, since there is no three-cycle. A single side permits either endpoint. Remove a common vertex, or any vertex if all sides were blue. In clockwise order starting at its successor, the other $b$ vertices are joined by $b-1$ intact old blue sides. This also covers $n=4$. For the lower witness on $b$ vertices use a red star at one vertex and blue elsewhere. Its red edges all share that vertex and its blue paths omit it, establishing $R_{\mathrm{cyc}}(NM_4,MP_b)=b+1$.
