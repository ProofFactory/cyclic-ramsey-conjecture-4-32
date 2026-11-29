# Independent audit of the full odd matching branch

**Verdict.** The proof establishes
\[
  R_{\mathrm{cyc}}(NM_{2k},MP_b)=k(b-1)+1
  \qquad (k\ge1\text{ odd},\ b\ge3).
\]
The upper bounds at \(b\ge5\) and \(b=4\) have direct mathematical proofs. They require neither a finite SAT certificate nor the stronger conjecture about rank lists at two cuts. The two large nests in the four-letter construction can require different cuts. Each is a legitimate witness on its own, and the endpoint count guarantees that **one of them** has at least \(k\) edges. I found no counterexample or substantive gap in the Ramsey theorem.

I audited the signed 49-line file `outputs/odd-branch-proof.md`, SHA-256 `7ba54f11b01e25dfdca12c6abd7e108bcdc8e592b4c1ceb14f093309905820ff`. The small [replay archive](full-odd-branch-checks.zip) includes that snapshot and the independent checks.

## Four-letter lemma and conversion to one cyclic witness

Fix the original clockwise opening. On a word \(w_1,\ldots,w_N\in[4]\), the admissible pairs are \(a<b\) with \(w_a\ge w_b\), including ties. The comparison direction stays fixed even when a selected matching is subsequently read from a different place.

**1. A balanced set of cuts exists.** Here is a prefix-sum proof of the critical monotonicity claim. Fix a group index \(i\), and write
\[
 A(t)=\#\{j\le t:w_j\ge i\},\quad B(t)=\#\{j\le t:w_j\le i\},\quad C(t)=A(t)+B(t).
\]
For neighbors \(a\le b\), the proposed difference at \(t\) is \(C(t)-A(a)-B(b)\). Thus the updated cut is the *first* \(t\) with \(C(t)\ge A(a)+B(b)\). It lies in \([a,b]\), since \(C(a)\le A(a)+B(b)\le C(b)\) and \(C\) is strictly increasing. Its overshoot is zero or one: the jumps of \(C\) are one or two. Equality at the left endpoint has zero overshoot. The threshold \(A(a)+B(b)\) is nondecreasing in each neighbor, so its first crossing is also nondecreasing. This includes coincident neighbors and absent letters.

Starting the interior coordinates at zero and updating them one at a time preserves their order. Each first update is nonnegative. At every later update, its two neighboring cuts are at least their values at that coordinate’s preceding update, by induction on the update sequence. Hence each coordinate is nondecreasing. A changing sweep increases the integer sum of the four interior cuts, bounded by \(4N\). A complete sweep with no change fixes all four equations simultaneously. The prefix-sum argument uses the actual order of letters throughout.

**2. Pairing inside each group.** Split the gap \((t_i,t_{i+1}]\) at rank \(i\): send the letters of rank at most \(i\) left and the remaining letters right. The initial gap goes entirely to group 1 and the final gap to group 4. Every position is assigned once. Group \(i\) receives earlier letters of ranks at least \(i\), and later letters of ranks at most \(i\). Its two list lengths differ by zero or one, with a possible surplus on the earlier side. Delete that one surplus vertex. If the two ordered lists are \(a_1<\cdots<a_s<b_1<\cdots<b_s\), then \(a_j b_{s+1-j}\) is a red pair for every \(j\). Their endpoints form a linear nest. If the shorter list is empty, at most one vertex was assigned to the group.

**3. Precisely which nests join.** Group \(i\) uses positions in \((t_{i-1},t_{i+1}]\). Groups 1 and 3 live in disjoint intervals, as do groups 2 and 4. If the respective linear nests in either pair have endpoint words \(UU^R\) and \(VV^R\), the clockwise word of their union is \(UU^RVV^R\). Open it at the first symbol of \(U^R\). The resulting word is
\[
 U^R V V^R U=(U^R V)(U^R V)^R .
\]
The labels in \(U^RV\) are distinct because the two matchings have disjoint endpoints. No edge orientation or word comparison is recomputed. An empty component leaves the other nest unchanged. This gives two vertex-disjoint cyclic matchings, each with its own opening. The word \(11223344\) illustrates why that distinction matters: its only red pairs are the four adjacent equal-letter pairs, and no three can lie in a single cyclic nest.

**4. Counting and sharpness.** Write \(h_1,h_2\) for the sizes in edges of the two resulting matchings. The four discarded surpluses give \(2(h_1+h_2)\ge N-4\). If \(N\ge4k+1\), then \(h_1,h_2\le k-1\) would give at most \(4k-4\) covered vertices, strictly below \(N-4\). Any \(k\) edges of the larger matching retain their nesting order. The loss of four vertices can actually occur. For odd \(k\), take the sorted word \(1^k2^k3^k4^k\). Each red edge stays within its own odd block, and even two disjoint matchings together must leave a vertex unmatched in every block. A single cyclic nest can draw from at most two of the four blocks, since three edges in three different blocks make three separated endpoint pairs. Its depth is at most \(2\lfloor k/2\rfloor=k-1\). Thus the four-letter length threshold \(4k+1\) is sharp for odd \(k\).

**5. From the word back to a coloring.** Let \(q=b-1\ge4\). A longest forward blue path ending at a vertex has between 1 and \(q\) vertices. A blue edge to a later vertex strictly increases that rank. The four most frequent classes retain at least \(4(kq+1)/q=4k+4/q>4k\) positions, hence at least \(4k+1\). Empty classes may be included in the averaging and ranks must be relabeled **in increasing order of their original values**. The physical cyclic order and every induced weak inversion survive restriction. The resulting \(k\)-edge red nest is a copy in the original coloring. The general-alphabet version in the accompanying note also works: pairing group \(i\) with \(i+\lfloor q/2\rfloor\) modulo \(q\) always selects two disjoint intervals for \(q\ge4\). Summing the pairwise bounds gives \(qH\ge N-q\) for the full word.

## Four-vertex blue path and the degree-sum proof

Let \(H\) be the greatest red nesting depth. Four selected vertices contain a blue cyclic \(MP_4\) exactly when **at least three** of their four perimeter edges are blue. In particular the all-blue perimeter qualifies. Suppose no such path exists.

**The separated cliques.** Fix a blue edge \(vw\) and suppose first that \(d(v)\ge2\). Reading clockwise after \(v\), let \(p,z\) be its first and last blue neighbors. Put \(I=[p,z]\) and let \(J\) be its complementary interval, which contains \(v\). For an interior \(x\) of \(I\) and any distinct blue neighbor \(y\) of \(v\), the edge \(xy\) must be red. If \(y<x\) in this reading, the order \(z,v,y,x\) would otherwise be a blue path. If \(x<y\), use \(x,y,v,p\). The strict inequalities ensure four distinct vertices in both cases, including \(y=p\) or \(y=z\). Among neighbors of \(v\) only \(pz\) could therefore be blue. Deleting \(p\) gives a red clique of size \(d(v)-1\) in \(I\).

Apply the interior observation with \(y=w\). No interior vertex of \(I\) is in \(N_B(w)\). If \(w\) is interior, apply the observation again with \(x=w\) and successively \(y=p,z\) to exclude both endpoints from \(N_B(w)\). If \(w\) is an endpoint, its only possible neighbor in \(I\) is the other endpoint \(u\). There are now two possibilities. If all of \(N_B(w)\) lies in \(J\), the same neighborhood observation at \(w\) leaves a red clique there after at most one deletion. If \(wu\) is blue, then \(v,w,u\) form a blue triangle, so \(vu\) is a blue edge inside \(N_B(w)\). By that same observation it is the only such edge. Removing \(u\) simultaneously eliminates the last neighbor in \(I\) and leaves the other \(d(w)-1\) neighbors red-complete in \(J\). When \(d(v)=1\), take \(I=\{w\}\) and use the empty first clique. If \(d(w)=1\), the second may be empty. These cases establish the separated-neighborhood claim as stated.

**The arithmetic.** The two cliques yield nests in disjoint intervals and can be joined by the same rotation as above. Consequently each blue edge satisfies
\[
 H\ge\lfloor(d(v)-1)/2\rfloor+\lfloor(d(w)-1)/2\rfloor
   \ge (d(v)+d(w)-4)/2.
\]
For each endpoint-sum residue \(s\bmod n\), the involution \(x\mapsto s-x\) pairs its nonfixed points in reverse order and hence gives a single cyclic nest. For odd \(n\), rotate the one fixed point to zero. For even \(n\), an even residue rotates to zero and omits the two antipodal fixed vertices, and an odd residue rotates to \(n-1\) and pairs every vertex. Each edge belongs to exactly one residue, so \(|E_R|\le nH\). For average blue degree \(\bar d\) this gives \(\bar d\ge n-1-2H\).

If a blue edge exists, the mean of its endpoint-degree sum is \(\sum_v d(v)^2/|E_B|\ge 2\bar d\). There is an edge attaining at least that value, so \(H\ge \bar d-2\ge n-3-2H\). Hence \(n\le3H+3\). If the graph has no blue edge, \(H=\lfloor n/2\rfloor\) gives the same bound directly. At \(n=3k+1\), integrality forces \(H\ge k\). No cut-dependent rank hypothesis is used here.

**Boundary test.** For \(n=9\), color circular distances 1 and 2 red. The blue graph is 4-regular, avoids the four-path, and \(H=2\). At \(v=0\) its extreme blue neighbors are 3 and 6, and \(0,3,6\) is a blue triangle. This single example realizes the exception in the separated-clique proof, both floor losses in the degree inequality, and equality in \(n\le3H+3\). More generally equality (with blue edges present) forces blue regularity, degree \(H+2\), and exactly \(H\) red edges in every residue class. Odd \(H\) would make the regular degree odd and the exact floor inequality would give \(H\ge H+1\). Every even \(H\ge0\) is attained at \(n=3H+3\) by the distances construction for odd \(k=H+1\).

## Three-vertex endpoint and lower construction

On three cyclically ordered vertices any pair of incident blue edges is a blue path after a rotation. Thus blue edges in an avoiding coloring form a matching. At order \(2k+1\) at most \(k\) blue edges can hit the \(2k+1\) disjoint endpoint-sum classes, each of which is a cyclic \(k\)-nest. An untouched class is red. This proves the upper bound at \(b=3\).

For any odd \(k\ge1\), place \(k(b-1)\) vertices on a circle, and color exactly the edges of shorter circular distance at most \(k-1\) red. The middle pair of a cyclic \(k\)-nest has \(k-1\) selected vertices strictly on **each** side, so its distance is at least \(k\) and it is blue. Each clockwise blue step advances at least \(k\) positions. The \(b-1\) steps of a blue path would advance at least the entire circumference, whereas distinct vertices in clockwise order span at most one less. At \(k=1\) this is the all-blue graph on \(b-1\) vertices, and the upper bound is also immediate on \(b\) vertices. For even \(k\) the upper arguments remain valid, while this middle-edge exclusion uses oddness. The result settles the entire odd branch of the published conjecture.

## Independent counterexample searches

The checks were run sequentially when replaying the delivered archive. They process one word or one admissible graph at a time. The native checkers ran within a 28 MiB address-space limit. These computations test the arguments and their corner cases. The proofs above cover all parameters.

| Check | Coverage and result |
|---|---|
| Construct the four cut groups | All 349,525 four-letter words of lengths 0–9. Checked red edges, absence of endpoint reuse, and both actual cyclic orders. All 24 update schedules were tested on lengths through five. Another 808 cases exercised ties, shifted openings, repeated letters and sorted sharpness examples, including words through length 257. |
| Search directly for two nests | All **5,592,405** words of lengths 0–11. The checker enumerates disjoint pairs of endpoints, tests whether the edges admit a partition into two cyclic nests by finding a separate odd endpoint-sum axis for each, and checks the original word for the required inversions. Every word passed without using the balanced cuts. Only small pattern lists are retained. |
| Check every \(MP_4\)-free blue graph through order 9 | At order 9, all **16,273,912** admissible labeled graphs and **318,413,160** oriented blue edges passed. There were 20,949,966 orientations in the exceptional triangle case. The nine-vertex distance construction was the unique labeled admissible graph of red depth two in that fixed cyclic order. |
| Check the separate ternary claims | Direct nesting recurrences reproduced the three base words at \(k=5,7,9\). Streaming all weakly increasing equal-half ternary words for \(k=1,3,5,7,9\) gave minimum depths \(1,3,5,7,9\). The source’s 14-support symbolic cover also replayed under a 64 MiB address-space cap using ISL 0.27/GMP. |

The ternary examples for odd \(k\ge11\) follow by deleting two positions from each long block of the displayed word. A long block without its own internal matching edge uses at most seven matched vertices because all edges between different long blocks are blue. At its minimum length nine it has the two unused vertices required for deletion. At most two long blocks can contain internal matched edges. This reduces \(k\) by two while losing at most two red edges. The base depths and the two disjoint same-rank cliques establish the claimed depth \(k-1\). For the equal-semicircle variant, both sides of a block pair are ordered in opposite directions. The multiplicity constraints count each used endpoint, including both ends of an internal pair, and the 14 patterns cover the stated integer domain. The unrestricted two-cut word implication remains a separate question in the reviewed material. No part of the Ramsey theorem depends on it.

## Wording and literature

Three short clarifications would make the proof unambiguous. At line 13, state **“at most two vertex-disjoint cyclic nests”**, or expressly allow empty nests. The increasing word \(1234\) has no red edge and \(11234\) has just one. A statement requiring two nonempty disjoint nests would fail. The counting proof already uses the correct convention. At line 23, write **“at least three blue perimeter edges”**. At line 11 the relabeling of the four selected classes must preserve their original rank order. All three clarifications are consistent with the detailed notes.

Bašić, Damnjanović, Stevanović and Stošić posed the odd and even formulas together. Kucheriya, Petr and Yan established the all-parameter lower bound, the \(b=3\) matching–star endpoint, and the endpoint-sum extremal edge count used at \(b=4\). Damnjanović, Furmanov, Maccarello and Menet restate the endpoint-sum observation in Lemma 4.1. Table 20 already contains the odd \(b=4\) values 10, 16 and 22 for \(k=3,5,7\). I found no earlier proof of the general odd upper bound, the four-group covering argument, or the general separated-neighborhood upper bound in the primary sources checked. The scoped priority finding is separate from the mathematical verdict. [Bašić et al., Conjecture 4.32 and Table 20](https://arxiv.org/html/2604.16188v1#S4.T20) · [Kucheriya et al., Proposition 3.2 and Theorem 3.3](https://arxiv.org/pdf/2611.08375v1#page=8) · [Kucheriya et al., Proposition 3.9](https://arxiv.org/pdf/2611.08375v1#page=13) · [Damnjanović et al., Lemma 4.1](https://arxiv.org/pdf/2611.26896v1#page=10)

**Signed by Codex, independent mathematical audit, 27 November 2026.**
