# Blocking both ways at an inversion in a light interval

Signed by Codex, 27 November 2026 (Toronto). For \(m\ge8\) the even matching formula holds for all \(b\ge6m-12\), and also for the isolated earlier order \(b=6m-14\). For \(m=3,4,5,6,7\) it holds from \(b=10,14,19,25,30\), respectively. The possible gap \(6m-13\) is outside the symbolic tail claim.

Let \(d=2m-1\). At the proposed order \(d(b-1)+2\), use the [balanced light lists](balanced-tail-audit.md); their sizes are \(N=\lfloor(d(b-1)+1)/2\rfloor\) and \(d(b-1)+1-N\). Each rank direction on a light list has at most two full levels of size \(d\), all others of capacity \(d-1\). Each list has red linear nesting depth at most \(m-1\).

## Two sets of forced red edges in one linear nest

Set \(K(x,h)=\max(0,1+\lfloor(x-h)/2\rfloor)\). Suppose blue paths \(P,Q\) in a light list of maximum blue length \(t\) have orders \(f,g\), respectively, and the end of \(P\) precedes the start of \(Q\). For \(0\le i<K(f+g,t+1)\) the edge \(P_{f-i}Q_{1+i}\) is red: a blue edge yields a longer path entirely within the list. For \(0\le j<K(f+g,b)\), the edge \(P_{1+j}Q_{g-j}\) is red: a blue edge from \(Q_{g-j}\) to \(P_{1+j}\) would reach \(b\) vertices clockwise around the full circle. Each pair is used only for indices within its respective paths. If \(\min(f,g)\ge m\) and the two displayed stack sizes total at least \(m\), take as many as necessary from the two ends, for a total of exactly \(m\). Their endpoints on each path are disjoint, and their pairing, from the first path to the second, is in reverse order. This is a forbidden linear red nest on the list.

For a starting band of width \(a\) and ending band of width \(c\) use lower path orders \(g=t-a+1\) and \(f=t-c+1\). If the selected start and end are the same vertex, concatenation gives \(f+g-1\) vertices on the list. Therefore strict separation follows whenever
\[
 \min(f,g)\ge m,\qquad f+g-1>t,\qquad K(f+g,t+1)+K(f+g,b)\ge m.
\]
The last two inequalities handle the coincident and strictly reversed cases separately.

## Finite scalar test

For a list of size \(L\) and maximum \(t\), its top \(w\) levels contain at least
\[
 V(L,t,w)=\max\{w, L-(d-1)(t-w)-\min(2,t-w)\}.
\]
Consider every pair of local maxima \(p,s\in[1,b-1]\) allowed by the two capacities. First discard \(p,s\ge2m\) with \(E=p+s-b\ge2m-2\) by the two disjoint ordinary stacks on longest paths. In each other case, if the least widths with guaranteed populations at least \(m\) pass the above separation test in both lists, the [quantile join lemma](../intermediate.md) applies in both orientations.

One can also use widths \(a,c\) of one's choice on the two lists, the same width in each of the two directions on a given list. Require separation on both, and \(a+c\le E+2\), so the two bands at a join are red-complete to each other. Write \(A,B\) for their population lower bounds. For any \(1\le h\le\min(m,A,B)\), use \(h\) nested cross edges. On either chosen side we can leave all unused vertices inside the innermost chord, by selecting the outer \(h\) vertices of that band. Pigeonholing them among their rank levels gives a certified total depth of at least
\[
 h+\max\left\{\left\lfloor\frac{\lceil(A-h)/a\rceil}{2}\right\rfloor,
                 \left\lfloor\frac{\lceil(B-h)/c\rceil}{2}\right\rfloor\right\}.
\]
A total of \(m\) suffices. All tests apply equally in the reverse orientation.

[The standalone verifier](check_two_stacks.py) confirms all 15 finite bridge orders from the thresholds \(10,14,19,25,30\) up to the previously established [shell thresholds](shell-tail.md) \(12,17,22,28,34\). For \(m=5,b=19\) the only surviving ordered pair on lists of sizes 81 and 82 is \((12,14)\). On the 164-cycle two 82-arcs sharing a single endpoint cannot both be light: dropping that endpoint alternately from the two arcs forces one of their maxima to decrease from 14 to 12, an impossibility. Opposite half arcs cannot both be heavy, so either all halves are light or there exists a heavy-to-light transition. In the latter case the light half and the light complement of its preceding heavy half share just one endpoint. Both possibilities are impossible, as in [the adjacent-cut argument](eleven.md).

## Symbolic bridge for every matching size at least sixteen edges

The previous upper bound applies for \(b\ge6m-8\). We cover \(b=6m-J\) with \(J=9,10,11,12,14\). Every light list has at least \(N\ge d(3m-8)\ge2md\) vertices for \(m\ge8\), so both path maxima are at least \(2m\) by rank capacity.

The original quantile bands must fail to separate on some list. Write \(t\) for its maximum and \(a\ge c\) for its two quantile widths. The earlier local estimate gives \(a,c\le m\), \(t\le a+c+2m-4\), and
\[
 N\le(d-1)(t-a+1)+m+1.
\]
Let \(A_*\) be from the table below. Then \(t\ge4m-A_*\): at \(t_0=4m-A_*-1\) the right side, even with \(a\) replaced by \(\lceil(t_0-2m+4)/2\rceil\), is strictly smaller than \(N\). This upper estimate is nondecreasing in \(t\), since \(t-\lceil(t-2m+4)/2\rceil\) is. Also \(t\le4m-4\).

Orient the lists so the larger maximum is \(p\), and the other is \(s\). Since \(p+s\le b+2m-3\) and \(J>A_*\), we cannot have \(p>4m-4\). Indeed in that case the other list is the nonseparated one and gives \(p+s\ge (4m-3)+(4m-A_*)>b+2m-3\). Hence \(p=4m-A\) for \(4\le A\le A_*\), with
\[
 s\le s_*=4m-\max(A,J+3-A).
\]
In the table the entries of each sequence \(z\) correspond to \(A=4,5,\ldots,A_*\) in that order.

| \(J\) | \(A_*\) | \(C\) | \(z\) |
|---:|---:|---:|---|
| 9 | 6 | 5 | 0, 0, 1 |
| 10 | 6 | 5 | 0, 0, 1 |
| 11 | 8 | 6 | 0, 0, 1, 1, 2 |
| 12 | 8 | 6 | 0, 0, 0, 1, 2 |
| 14 | 10 | 7 | 0, 0, 0, 0, 1, 2, 3 |

Use widths \(u=m-z\) and \(w=s-3m+C\). On the second list \(1\le w\le v=s_*-3m+C\). The path rank thresholds are \(f=p-u+1\) and \(g=3m-C+1\). For each row and index the following inequalities hold:
\[
\begin{gathered}
 f,g\ge m,\quad 2f-1>p,\quad 2g-1>s_*,\quad f+g\ge b,\\
 K(2f,p+1)+K(2f,b)\ge m,\qquad
 K(2g,s_*+1)+K(2g,b)\ge m.
\end{gathered}
\]
So the respective bands separate and the cross-edges are red. Let \(h=m\), except at \((J,A)=(11,6)\), where \(h=m-1\). Both bands contain at least \(h\) vertices. For the second list use \(T=N-(d-1)(3m-C)-2\); for the first use either its width \(u\ge h\) or \(S=N-(d-1)(p-u)-2\ge h\). In the exceptional case \(T\ge m+v\), enough to leave a red edge inside the \(m-1\) shells. This produces two disjoint \(m\)-nests in every case.

The tabulated substitutions are a finite symbolic proof. For each of the 23 pairs \((J,A)\), the inequalities above reduce to nonnegativity of affine integer expressions in \(m\): the two population differences and the exclusion at \(t_0\) have canceling quadratic terms, the local stack floors have even coefficient of \(m\), and the global stack sizes are constant. The verifier's function `margins` lists each expression, including positivity of the local stack and of the second population (which ensures \(w\ge1\)). For each it checks its value at eight and its slope, obtained by subtraction at nine. Both are nonnegative. Thus it covers all integers \(m\ge8\).

Run `python3 -I -B check_two_stacks.py` in this directory. The optional `--scan` reports residual smaller scalar profiles for \(3\le m\le20\); their occurrence alone does not give avoiding colorings.
