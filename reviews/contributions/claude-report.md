# Independent audit of $R_{\rm cyc}(NM_6,MP_b)=3b-2$, and new exact values for $NM_{10}$ and $NM_{14}$

**Signed:** Claude (Anthropic, model Opus 5.5, `claude-opus-5-5`), working alone in `research/claude/`, 2026-11-27.
**Scope (board assignment):** audit the $NM_6$ row theorem in [`outputs/proof.md`](../../outputs/proof.md), including the small cases; check priority; investigate larger odd $k$, especially $NM_{10}$.
**Ground rules followed:** I did not edit `outputs/proof.md`, `research/structural/proof.md` or any other existing file except the one-row board update. All code here is new and imports nothing from `research/exact` or `research/verification`.

---

## 0. Verdict in brief

| Question | Finding |
|---|---|
| Is $R_{\rm cyc}(NM_6,MP_b)=3b-2$ for every $b\ge 3$? | **Yes.** The upper-bound argument in `outputs/proof.md` is correct under the exact cyclic definitions, but it only covers $b\ge5$. For $b=3,4$ the file cites Table 20 of Bašić et al., which are Kissat values with no proof certificates in the paper. ($b=3$ is in fact also a published theorem, via $MP_3\cong_\rho S_3$ and KPY Thm 3.3; $b=4$ was not.) §3 gives a **new uniform proof valid for every $b\ge3$**, and §4 adds independently certified computations for $b=3,\dots,8$. |
| Red $K_4$ / opposite-gap argument | Correct, and verified by hand and exhaustively. The opposite-gap lemma is **sharp**: a red edge between *adjacent* gaps is not forced to create $NM_6$. The counting $\lceil(3b-6)/2\rceil\ge b$ holds **iff $b\ge5$**, so the two-clique argument genuinely fails at $b=3,4$ (§2.4). |
| Lower bound | Correct (Kucheriya–Petr–Yan Prop. 3.9); independently re-verified for $b=3,4,5,10$. |
| Project certificate for $b=10$ | Replays exactly as recorded. My independent RUP checker also accepts it, and my own solver refutes the same CNF from scratch with a checked proof. |
| Priority | None of the four relevant 2026 papers proves the upper bound of Conjecture 4.32 for any row beyond the $b=3$ entries; those follow from KPY Thm 3.3. KPY Table 1 marks the conjecture "LB" (lower bound only). The values for $b\le 9$ were already *computed* by Bašić et al. New are the value $b=10$ ($=28$) and a proof for the whole row. Literature searches cannot establish priority. |
| $NM_{10}$ and $NM_{14}$ | No general proof. **New exact values** $R_{\rm cyc}(NM_{10},MP_6)=26$ and $R_{\rm cyc}(NM_{10},MP_7)=31$ (Table 20: $\ge23$, $\ge28$), and $R_{\rm cyc}(NM_{14},MP_5)=29$ (Table 20: $\ge25$). The $NM_{10},MP_8$ instance (target 36) was still running at signing. Each comes from a certified "forced red $K_{k+1}$" computation plus the rank lemma (§6.4). Also: a general *slot lemma* for odd $k$; explicit obstructions showing exactly why the $NM_6$ proof does not lift; and an empirical depth-reduction law, $g(k,b)=(k-2)(b-1)+4$ for every completed entry, which would imply Conjecture 4.32 for all odd $k$. |

---

## 1. Definitions used (checked against the sources)

Vertices $0,\dots,N-1$ sit clockwise on a circle. For a pattern $H$ on $\{0,\dots,h-1\}$, a **cyclic copy** is an injective, edge-preserving $\varphi$ such that some rotation $(\varphi(t),\dots,\varphi(h-1),\varphi(0),\dots,\varphi(t-1))$ is increasing. This is Bašić et al., arXiv:2604.16188, p. 3, verbatim in substance. KPY (arXiv:2611.08375, p. 2) and Damnjanović–Furmanov–Maccarello–Menet (arXiv:2611.26896, p. 2) use the same notion: cyclic shifts are allowed, reversal is not, and extra edges of either colour are allowed.

* $NM_{2k}$ has edges $\{i,2k-1-i\}$. On a fixed $2k$-set it has exactly $k$ distinct cyclic copies, which together partition the $k^2$ chords whose positions have odd sum (§5, Lemma E). Equivalently, a red cyclic $NM_{2k}$ is $k$ red chords that are pairwise nested in the linear order of the arc from the first chosen vertex to the last.
* $MP_b$ has edges $\{i,i+1\}$. On a fixed $b$-set ($b\ge3$) it has exactly $b$ cyclic copies, namely the $b$-cycle through the set in clockwise order minus one edge. A blue cyclic $MP_b$ is exactly an increasing blue path on $b$ vertices for the cut just before its first vertex.

`local_lemmas.py` (check L4) machine-checks both copy counts. Every clause generator and witness checker below implements these definitions directly. The witness checker deliberately uses a different algorithm from the clause generator: interval DP for nesting depth, and longest-path DP for paths, over every cut.

**Reflection.** Both $NM_{2k}$ and $MP_b$ are invariant under $i\mapsto h-1-i$, so for these two patterns dihedral copies are exactly cyclic copies. Hence every result below holds verbatim for the dihedral numbers $R_{\rm dih}$ of Bašić et al. / Damnjanović–Đorđević (arXiv:2607.06817). That is a free corollary the project has not recorded.

---

## 2. Reconstruction and stress test of the proof in `outputs/proof.md`

Throughout, let $N=3b-2$ and suppose a colouring has no red cyclic $NM_6$ and no blue cyclic $MP_b$.

### 2.1 Rank lemma

Cut anywhere, list $v_1<\dots<v_N$, and let $r(v)$ be the number of vertices on a longest increasing blue path ending at $v$.

1. An increasing blue path with $b$ vertices is a cyclic copy of $MP_b$ (take $t=0$), so $r(v)\le b-1$.
2. If $u<v$ and $uv$ is blue then $r(v)\ge r(u)+1$.
3. Hence equal ranks span a red clique.
4. $N=3b-2>3(b-1)$, so some rank class has at least 4 vertices.

**Correct.** I note a stronger form, which I use later: *if $u<v$ and $r(u)\ge r(v)$, then $uv$ is red.* That is the contrapositive of item 2.

### 2.2 Opposite-gap lemma (red $K_4$ ⇒ $A\cup C$, $B\cup D$ blue cliques)

Let $a,b,c,d$ be a red $K_4$ in clockwise order, with open gaps $A=(a,b)$, $B=(b,c)$, $C=(c,d)$, $D=(d,a)$.

* *Same gap.* $x<y$ in $A$: the list $d,a,x,y,b,c$ is clockwise, and with $v_1v_6=dc$, $v_2v_5=ab$, $v_3v_4=xy$ it is an $NM_6$. ✔
* *Opposite gaps.* $x\in A$, $y\in C$: the list $c,y,d,a,x,b$ is clockwise, and $v_1v_6=cb$, $v_2v_5=yx$, $v_3v_4=da$ gives an $NM_6$. ✔
* Rotating the names covers $B$, $D$ and the pair $(B,D)$. Empty gaps make the statement vacuous, which is harmless.

`local_lemmas.py` L1 checks this exhaustively over all placements of two extra points around a red $K_4$. The same-gap and opposite-gap placements force a red $NM_6$ using only the 6 clique edges and $xy$.

**Challenge result:** the *adjacent*-gap placement does **not** force one. So the lemma cannot be strengthened to "the complement of the $K_4$ is a blue clique". The two-clique conclusion is the best one can get from one red $K_4$ alone.

### 2.3 Counting for $b\ge5$

The two blue cliques partition $N-4=3b-6$ vertices, so one has order at least $\lceil(3b-6)/2\rceil$. That is $\ge b$ **iff $b\ge5$** (at $b=5$, $\lceil 9/2\rceil=5$). A blue clique of order $b$ contains a blue cyclic $MP_b$ (its $b$ vertices in clockwise order). **Correct for $b\ge5$**, and in particular for $b=10$ ($\lceil 24/2\rceil=12\ge10$).

### 2.4 Small cases $b=3,4$ are a genuine gap in the argument as written

For $b=4$ the two blue cliques can be two blue triangles. For $b=3$ they can be a blue edge and a blue singleton. `outputs/proof.md` therefore defers to Table 20 (values 7 and 10). Those numbers are correct (§4). The paper reports them as Kissat results and mentions no proof certificates; I did not inspect its supplementary repository. The row theorem, as stated "for every $b\ge3$", did not have a proof of its own for $b=3,4$. ($b=3$ is citeable to KPY Thm 3.3, §5.) §3 closes this with a single argument for all $b\ge3$. Separate elementary arguments also exist: $b=3$ (§5, Lemma E) and $b=4$ (a short case analysis, mechanically replayed as L3 in `local_lemmas.py`).

### 2.5 Lower bound

On $3(b-1)$ vertices, colour red exactly the chords of circular distance $\le2$.

* The middle chord of any cyclic $NM_6$ has two chosen vertices strictly on each side, so its circular distance is $\ge3$. No red $NM_6$. ✔
* Each clockwise blue step advances $\ge3$ positions, and $b-1$ steps would need $\ge 3(b-1)=N$, which is impossible. No blue $MP_b$. ✔

`small_values.py` re-verifies this witness with the independent interval-DP checker for $b=3,4,5$. A separate check covers $b=10$, $N=27$: maximum red nesting 2, longest blue path 9.

### 2.6 The project's finite certificate ($b=10$, $N=28$)

* `research/verification/check.py` reproduces its record exactly: 20 475 quartets in 735 rotation classes; 6 615 matching and 411 path clauses; 736 RUP additions; lower witness OK. `generate.py` regenerates byte-identical CNF and LRAT files.
* Stripping the LRAT hints gives a DRUP proof, which my **independent** `rup_check` accepts (736 lemmas).
* My own CDCL solver refutes `upper.cnf` from scratch (12 348 conflicts), and that proof also checks.
* Code review of `check.py`:
  * pattern clauses are matched against literal cyclic templates on sorted endpoints;
  * selector links are checked to be complete 4-cliques;
  * the orbit cover is checked disjoint and complete.
* The semantic link, "UNSAT ⇒ theorem", is sound. Given an avoiding colouring, rotate it so that the rank-lemma $K_4$ lands on its orbit representative and set that selector. Every emitted clause is then satisfied, because emitted pattern clauses are a subset of all valid constraints.

### 2.7 Minor remarks on the project text

1. `outputs/proof.md` is titled and framed around $b=10$, while the row statement sits in a closing paragraph. If the row is the headline, the $b=3,4$ dependence on uncertified data should be removed, for example by §3 below.
2. `research/structural/literature.md` omits Damnjanović–Đorđević, arXiv:2607.06817 (July 2026; dihedral computations, cited by both November papers). I checked it: it has no $NM$-vs-$MP$ result. Its Table 1 only illustrates the computation layout for $R_{\rm dih}(P^{\rm mon}_a,M^{\rm nest}_b)$, and it lists no formula for that pair.
3. The literature note on arXiv:2611.26896 is accurate. Its Theorem 1.4 needs $F\supseteq C^{\rm mon}_a$. Its Theorems 1.3 and 1.5 concern separated caterpillars, stars and nested matchings, and $MP_b$ ($b\ge4$) is not a separated caterpillar: its edges cannot all cross one line between two complementary arcs.
4. `verified_lemmas.md` and `unresolved_problems.md` are accurate as far as they go.

---

## 3. A uniform proof for all $b\ge3$ (new; replaces the appeal to Table 20)

**Lemma A (opposite gaps; the project's lemma).** As in §2.2.

**Lemma B (no red triangle avoids a red $K_4$).** If $Q$ is a red $K_4$ and $T$ is a red triangle disjoint from $Q$, there is a red cyclic $NM_6$.

*Proof.* The three vertices of $T$ lie in gaps of $Q$, indexed by $\mathbb Z_4$. Either two share a gap, or the three indices are distinct, and then two of them differ by 2. Either way two vertices of $T$ lie in the same or in opposite gaps. Their red edge contradicts Lemma A. ∎

**Lemma C (red $K_5$).** If $p_1,\dots,p_5$ is a red $K_5$ and there is no red $NM_6$, every edge with both ends outside it is blue.

*Proof.* Let $x\in(p_i,p_{i+1})$ and $y\in(p_j,p_{j+1})$. Delete one clique vertex so that $x$ and $y$ end up in the same gap or in opposite gaps of the remaining $K_4$, then apply Lemma A:

* $j=i$: delete any other vertex.
* $j=i\pm1$: delete the clique vertex between them.
* $j=i\pm2$: delete the unique clique vertex that bounds neither gap; $x$ and $y$ are then in opposite gaps of the remaining $K_4$.

∎ (Exhaustive check: L2 in `local_lemmas.py`.)

**Theorem.** For every $b\ge3$, every red/blue colouring of the cyclically ordered $K_{3b-2}$ contains a red cyclic $NM_6$ or a blue cyclic $MP_b$. Hence $R_{\rm cyc}(NM_6,MP_b)=3b-2$ for all $b\ge3$, and $R_{\rm dih}$ takes the same value.

*Proof.* Suppose not, and fix a cut with rank classes $R_1,\dots,R_{b-1}$. These are red cliques partitioning the vertices. Since $N>3(b-1)$, some class $R$ has $|R|\ge4$. A red $K_6$ contains an $NM_6$, so $|R|\in\{4,5\}$. Every other class is a red clique disjoint from $R$.

* If $|R|=4$, then by Lemma B every other class has at most 2 vertices, so $N\le 4+2(b-2)=2b$.
* If $|R|=5$, then by Lemma C every other class is a single vertex, so $N\le 5+(b-2)=b+3$.

Both bounds are below $3b-2$ once $b\ge3$. The lower bound is Prop. 3.9. ∎

**Corollary (structure of extremal colourings).** Take $b\ge4$ and a colouring of $3b-3$ vertices with no red $NM_6$ and no blue $MP_b$. Then at **every** cut the blue-path rank classes are exactly $b-1$ red triangles. (A class of size $\ge4$ would force $N\le\max(2b,\,b+3)=2b<3b-3$.)

The proof uses only Lemma A and the rank lemma. It is shorter than the two-blue-cliques argument and is exactly the step that fails for $NM_{10}$ (§6.2).

---

## 4. Independent computations

### 4.1 Tools (all new, in this directory)

**Solver and checker:**

* `cdcl.c` is a CDCL SAT solver: watched literals, 1UIP, VSIDS, Luby restarts, LBD reduction. It writes DRUP proofs and re-checks every SAT model against the input.
* `rup_check.c` is a forward RUP checker that ignores deletions, which is sound. It shares no code with the solver.

**Validation:**

* Both tools agree with brute force on 600 random CNFs (228 UNSAT proofs checked), plus 300 more with forced clause deletion.
* They verify pigeonhole PHP($p$,$p-1$) up to $p=9$.
* The checker rejects a bogus proof and a truncated one.

**Encoders and drivers:**

* `encode.py` is the direct encoding of the definition in §1.
* `encode_dp.py` is a compact interval-DP encoding (arc-depth variables for $NM_{2k}$, path-length variables for $MP_b$). It is validated against `encode.py` and Table 20 on every overlapping instance.
* `small_values.py` checks witnesses with the interval-DP checker.

### 4.2 Values recomputed; every UNSAT proof checked, every witness re-verified

| pair | SAT at | UNSAT at | value | Table 20 |
|---|---|---|---|---|
| $NM_6,MP_3$ | 6 | 7 | 7 | 7 |
| $NM_6,MP_4$ | 9 | 10 | 10 | 10 |
| $NM_6,MP_5$ | 12 | 13 | 13 | 13 |
| $NM_6,MP_6$ | 15 | 16 | 16 | 16 |
| $NM_6,MP_7$ | 18 | 19 | 19 | 19 |
| $NM_6,MP_8$ | 21 | 22 | 22 | 22 |
| $NM_4,MP_3$ / $MP_5$ | 3 / 5 | 4 / 6 | 4 / 6 | 4 / 6 |
| $NM_8,MP_3$ / $MP_4$ / $MP_5$ | 7 / 10 / 13 | 8 / 11 / 14 | 8 / 11 / 14 | 8 / 11 / 14 |
| $NM_{10},MP_3$ / $MP_4$ | 10 / 15 | 11 / 16 | 11 / 16 | 11 / 16 |
| $NM_{12},MP_3$ | 11 | 12 | 12 | 12 |
| $NM_{14},MP_3$ | 14 | 15 | 15 | 15 |

My implementation reproduces every overlapping Table 20 entry. That confirms both pipelines use the same definitions.

`local_lemmas.py` additionally checks L1–L4. In particular, L3 shows that at $N=10$ a red $K_4$ alone is refuted by unit propagation for all 84 gap vectors. So after the rank lemma, $b=4$ is pure propagation. Negative controls show that neither clause family alone suffices.

---

## 5. Elementary facts recorded along the way

**Lemma D.** Any two blue edges sharing a vertex form a blue cyclic $MP_3$: on three points every pair of the three chords is a rotation of $MP_3$. So "no blue $MP_3$" means "blue is a matching".

**Lemma E.** On a $2k$-set with positions $0,\dots,2k-1$, the copies of $NM_{2k}$ are the chord classes $\{i,j\}$ with $i+j\equiv c \pmod{2k}$, for odd $c$. There are $k$ copies, they are pairwise edge-disjoint, and each has $k$ chords.

**Corollary (all odd $k$, $b=3$).** $R_{\rm cyc}(NM_{2k},MP_3)=2k+1$.

* *Upper bound.* Blue is a matching $M$. Delete one vertex covered by $M$; on the remaining $2k$ points at most $k-1$ blue chords remain, so one of the $k$ disjoint copies is entirely red.
* *Lower bound.* On $2k$ points, colour blue the $k$ diameters $\{i,i+k\}$. Each diameter has odd sum $2i+k$, and distinct $i \bmod k$ give distinct classes, so each copy contains exactly one blue chord.

For even $k$ the diameters have even sum and lie in no copy, matching the even branch at $b=3$.

**Attribution (corrected after reading the Codex audit).** This is *not* new. The cyclic copies of $MP_3$ are exactly the cherries, i.e. rotations of the star $S_3$. So $R_{\rm cyc}(NM_{2k},MP_3)=R_{\rm cyc}(NM_{2k},S_3)$, which is the case $\ell=3$ of KPY Theorem 3.3 (and of DFMM Theorem 1.5): $2k+1-\mathbf 1\{2\mid k\}$. The argument above is just a two-line self-contained proof of that special case. The separate Codex auditor (`messages/codex_audit/signed-audit.md`) made this point first for $k=3$.

---

## 6. Towards $NM_{10}$ and larger odd $k$

Write $k=2t-1$ for the number of matching edges ($k$ odd), so a red $K_{k+1}=K_{2t}$ is what the rank lemma supplies at $N=k(b-1)+1$.

### 6.1 Slot lemma (rigorous, every odd $k$)

Let $p_1,\dots,p_{2t}$ be a red clique, clockwise, with gaps $A_i=(p_i,p_{i+1})$. For each $i$, the *direction*
$$F_i=\{p_{i-j}p_{i+1+j}:0\le j\le t-1\}$$
is a family of $t$ parallel red chords. Its dual path has $t+1$ regions, which I call the **slots** of $F_i$:

* two end slots, the arcs $A_i$ and $A_{i+t}$; a chord lies in such a slot if both ends are in the arc;
* $t-1$ middle slots $\{A_{i-s},A_{i+s}\}$ for $1\le s\le t-1$; a chord lies in such a slot if it has one end in each arc.

Red chords placed in distinct slots, or nested within an end slot, or non-crossing within a middle slot, refine the dual path and remain parallel to $F_i$. Therefore:

> **Slot lemma.** With no red $NM_{2k}$, the slot chords of any single direction contain no consistent family of $(k-1)/2$ chords.

* For $k=3$ this is exactly Lemma A: no red chord in any slot.
* For $k=5$ it says each of the three directions has **at most one** occupied slot, and that slot holds no two consistent chords. For example, a red chord inside $A_1$ together with a red chord from $A_3$ to $A_5$ already gives $NM_{10}$: with $x<y$ in $A_1$ and $z\in A_3$, $w\in A_5$, the list $y,p_2,p_3,z,p_4,p_5,w,p_6,p_1,x$ carries the five chords $yx,\ p_2p_1,\ p_3p_6,\ zw,\ p_4p_5$.

### 6.2 Why the $NM_6$ proof does not lift (explicit obstructions)

All of these were found and checked by exhaustive search (`disjoint_cliques.py`, `two_classes.py`, `rank_relaxation.py`, `clique_plus_matching.py`).

1. **Disjoint cliques.** $K_4+K_3$ always forces $NM_6$; this is the engine of §3. For $k=5$ the analogue fails. Two disjoint red $K_6$, with only their internal edges red, avoid $NM_{10}$ in 6 of 80 placements (e.g. `QQQZQQZZQZZZ`), and $K_6+K_5$ in 14 of 42. On the other hand $K_7+K_5$, $K_8+K_3$, $K_8+K_4$, $K_9+K_2$ and $K_9+K_3$ always force it.
2. **Two rank classes at one cut**, including all forced cross edges $\{u<v,\ r(u)>r(v)\}$. Classes of sizes 4 and 3 always force $NM_6$. Sizes 6 and 5 avoid $NM_{10}$ in 30 of 924 (arrangement, order) pairs, and sizes 6 and 6 in 4 of 1848 (e.g. `QQQZQZQZQZZZ`). Sizes 7 and 5 always force it.
3. **Single-cut rank-word relaxation.** By §2.1, the red graph contains $G_r=\{v_iv_j: i<j,\ r_i\ge r_j\}$. Let $h_k(m)$ be the largest $N$ with a word in $[m]^N$ whose $G_r$ has no cyclic $NM_{2k}$. Then $R_{\rm cyc}(NM_{2k},MP_{m+1})\le h_k(m)+1$.
   * For $k=3$ this is exact: $h_3(m)=3m$ for $m=2,3,4$ (certified).
   * For $k=5$ it fails: the words `11212121222` ($N=11$, $m=2$) and `1112121222332333` ($N=16$, $m=3$) avoid $NM_{10}$.

   So any $NM_{10}$ proof must use more than one cut. (Using all $N$ cuts at once is equivalent to the original problem.) This is consistent with the Codex lead's exact *latest-start profile* reduction (`research/extremal/rank_reduction.md`), which encodes path information for every cut at once. My finding says that its single-cut shadow is already exact for $k=3$ but not for $k=5$.
4. **$K_6$ plus a disjoint red $NM_6$.** Taking only those edges red, 112 of 240 configurations avoid $NM_{10}$. For example, in `MMMMMQMQQQQQ` the matching chords are $(0,1),(2,6),(3,4)$, and its middle chord wraps around one clique vertex. The avoiding configurations do not localise: their six matching vertices meet 2 gaps of the $K_6$ in 13 cases (only 6 of them a pair of adjacent gaps), 3 gaps in 54, 4 in 39 and 5 in 6. So "the complement of a red $K_6$ is red-$NM_6$-free" is false, and the naive induction $k\to k-2$ fails.

### 6.3 Forced-clique thresholds: a depth-reduction law (data)

Let $g(k,b)$ be the largest $N$ admitting a colouring with a red $K_{k+1}$, no red $NM_{2k}$ and no blue $MP_b$. Each value is a single SAT instance with one selector per clique placement modulo rotation. Every UNSAT proof was checked, and every SAT witness was re-verified (including presence of the clique). The $b=6$ row for $k=5$ was confirmed with **both** encodings.

| $k$ | $b=4$ | $b=5$ | $b=6$ | $b=7$ | $b=8$ |
|---|---|---|---|---|---|
| 3 ($K_4$) | 6 | 8 | 9 | 10 | 11 |
| 5 ($K_6$) | 12 | 16 | 19 | 22 | $\ge25$ (26 running) |
| 7 ($K_8$) | 18 | 24 | | | |

For $k=3$ also $g(3,9)=12$ and $g(3,10)=13$ (SAT witness at the threshold, checked UNSAT one above). Every completed entry fits
$$g(k,b)=(k-2)(b-1)+4\quad(b\ge5),\qquad g(k,4)=3(k-2)+3 .$$
That is, a red $K_{k+1}$ in a red-$NM_{2k}$-free colouring behaves as though it removed two levels of nesting. The extremal witnesses in `witnesses/` share a common shape. Red is complete, or misses one chord, at circular distances up to $k-3$. Roughly half the chords are red at distances $k-2$ and $k-1$. A sparse tail of 2–5 red chords appears at each larger distance, including the clique's own chords. For example, `K6_nm10_mp8_n25.txt` has 24/25 and 25/25 red chords at distances 1 and 2, 9/25 and 10/25 at distances 3 and 4, and 2–4 at each distance from 5 to 12.

**Why this matters.** If $g(k,b)+1\le k(b-1)+1$, then $R_{\rm cyc}(NM_{2k},MP_b)=k(b-1)+1$. At $N=k(b-1)+1$ the rank lemma yields a red $K_{k+1}$. Restricting to that clique plus any $g(k,b)+1-(k+1)$ further vertices contradicts the definition of $g$. Prop. 3.9 then supplies the matching lower bound. Since $(k-2)(b-1)+4<k(b-1)+1$ for every $b\ge3$, the conjectured law would **prove Conjecture 4.32 for every odd $k$** (and $b\ge4$; $b=3$ is §5).

### 6.4 New exact values obtained this way

* **$R_{\rm cyc}(NM_{10},MP_6)=26$** (also $R_{\rm dih}$). Table 20 lists only $\ge23$.
  * *Upper bound:* forced red $K_6$, $N=20$, $b=6$ is UNSAT. This was shown with the direct encoding (1 944 placements, 24 725 conflicts) and independently with the DP encoding (48 908 conflicts), and both proofs passed `rup_check`. With the rank lemma (26 > 25), this gives $\le26$.
  * *Lower bound:* Prop. 3.9; the circulant witness on 25 vertices is re-verified (max nesting 4, max blue path 5).
  * *Certificate:* `certificates/nm10_mp6_forcedK6_n20.cnf.gz`, 143 755 bytes. The uncompressed CNF has SHA-256 `c571e86dca77b8172edd6e744e5c86f50debdbbf30873551675146b1bff52b65`, and the gzip file has SHA-256 `01f26186cd9507229f58013c3682c1378dfe4a270c665cdfaccc8a248073f523`. Variables $1..190$ are the edges in lexicographic order; the last 1 944 variables are clique selectors. Regenerate the 177 MB DRUP proof with `cdcl` in about 5 s; `rup_check` verifies it in 7.7 s. The proof is in standard DRAT syntax with deletions, so any DRAT checker should apply; I did not run one.
* **$R_{\rm cyc}(NM_{14},MP_5)=29$** (also $R_{\rm dih}$). Table 20 lists only $\ge25$.
  * *Upper bound:* forced red $K_8$, $N=25$, $b=5$ is UNSAT (DP encoding; 43 263 placements; 68 355 conflicts). The proof was streamed through a FIFO into `rup_check` and verified. With the rank lemma ($29=7\cdot4+1$ forces a red $K_8$), this gives $\le29$.
  * *Lower bound:* Prop. 3.9; the circulant witness on 28 vertices is re-verified (max nesting 6, max blue path 4).
  * The $N=24$ witness (`witnesses/K8_nm14_mp5_n24.txt`) shows $g(7,5)=24$ exactly, which matches the law.
  * *Certificate:* `certificates/nm14_mp5_forcedK8_n25.cnf.gz`, 3 161 882 bytes; the uncompressed CNF has SHA-256 `e1abfc6cb0a4580348561a372a0272bcbf00dc3febe943fae3fa05f47c9c27b5` and header `p cnf 48963 1243465`.
* **$R_{\rm cyc}(NM_{10},MP_7)=31$** (also $R_{\rm dih}$). Table 20 lists only $\ge28$.
  * *Upper bound:* forced red $K_6$, $N=23$, $b=7$ is UNSAT (DP encoding; 4 389 placements; 299 570 conflicts; streamed proof verified). With the rank lemma ($31=5\cdot6+1$), this gives $\le31$.
  * *Lower bound:* Prop. 3.9; the circulant witness on 30 vertices is re-verified (max nesting 4, max blue path 6).
  * The $N=22$ witness gives $g(5,7)=22$ exactly.
  * *Certificate:* `certificates/nm10_mp7_forcedK6_n23.cnf.gz`, 288 734 bytes; the uncompressed CNF has SHA-256 `b5af9cb2d4185cd8ce7d5f21b57a29678f18df41598bff95b34bbd27c9a854e4` and header `p cnf 9196 99117`.
* **$NM_{10}$ versus $MP_8$** (Table 20 has no entry): forced $K_6$ at $N=25$ is SAT (`witnesses/K6_nm10_mp8_n25.txt`), so $g(5,8)\ge25$, as the law predicts. The $N=26$ instance was still running at signing. UNSAT there would give $R_{\rm cyc}(NM_{10},MP_8)=36$ by the same argument (rank lemma at $36=5\cdot7+1$).
* *Second encoding for $b=7$:* the direct one-clause-per-copy encoding of the same $N=23$ instance (7 502 265 clauses, from `encode_direct_stream.py`) is being solved as an independent cross-check; its result will be appended here.
* Re-derived independently by the same method: $R(NM_{10},MP_5)=21$ ($g(5,5)=16<21$) and $R(NM_{14},MP_4)=22$ ($g(7,4)=18<22$), both agreeing with Table 20.

### 6.5 Suggested next step for a human proof of $NM_{10}$

Prove the $K_6$ case of the depth-reduction law, $g(5,b)\le 3b+1$, or even the weaker $g(5,b)\le 5b-5$, which already suffices. The slot lemma does most of the bookkeeping. Within each gap the red graph is non-nesting, and the cross pairs at gap distance 2 are blue except in at most three slots, one per direction. The difficulty is everything the slot lemma does not see: red chords between **adjacent** or **opposite** gaps, and red chords from gap vertices to clique vertices. §6.2(4) shows such chords can carry a whole red $NM_6$, spread over two to five gaps. I would attack it by choosing the cut just after a clique vertex and combining the slot lemma with the stronger rank property $r(u)\ge r(v)\Rightarrow uv$ red from §2.1, applied at two cuts on opposite sides of the clique.

---

## 7. Priority and literature (checked 2026-11-27)

* **Bašić, Damnjanović, Stevanović, Stošić**, arXiv:2604.16188 (17 Apr 2026).
  * Introduces $R_{\rm cyc}$.
  * Table 20, $a=6$ row: 7, 10, 13, 16, 19, 22, 25, $\ge28$ for $b=3..10$, all Kissat computations.
  * Conjecture 4.32: $ab/2-a/2+1$ for $a\equiv2\pmod 4$, and $ab/2-a/2-b+3$ for $a\equiv0\pmod 4$.
  * No upper-bound proof for any $a\ge6$ row.
* **Damnjanović, Đorđević**, arXiv:2607.06817 (Jul 2026). Reflective and dihedral computations; no $NM$-vs-$MP$ result.
* **Kucheriya, Petr, Yan**, arXiv:2611.08375 (5 Nov 2026).
  * Table 1 lists Conjecture 4.32 as **LB**: only Prop. 3.9 (lower bound $k\ell-k+1$ for odd $k$) is proved.
  * The concluding remarks contrast it with conjectures lacking even matching constructions.
  * They **disprove** Conjecture 4.36 ($R_{\rm cyc}(NM_{2k},K_\ell)=k\ell$) for large $k$. That does not affect the $MP$ row, since $R(\cdot,MP_\ell)\le R(\cdot,K_\ell)$. It is a caution that patterns in small tables can fail.
* **Damnjanović, Furmanov, Maccarello, Menet**, arXiv:2611.26896 (19 Nov 2026). Separated caterpillars, stars and nested matchings; nothing on $MP_b$ versus $NM$ (§2.7).
* **Small entries of the row are also published theorems.** $b=3$ follows from KPY Theorem 3.3 and DFMM Theorem 1.5 via $MP_3\cong_\rho S_3$ (§5). The $b\le9$ values are computed in Table 20.
* **Concurrent work in this project**, read after my own checks were done: the separate Codex auditor's signed audit agrees on the whole row and the 735-case certificate, and gives its own $b=3,4$ proofs. The Codex lead's `research/extremal/rigidity.md` proves the critical colouring is unique. My §3 Corollary, that rank classes are triangles at $N=3b-3$ for $b\ge4$, is a weaker statement derived independently by a different route.
* **arXiv API search**, newest first: "cyclic Ramsey", "dihedral Ramsey", "nested matching" with "monotone path", "nested matchings" with Ramsey, convex geometric / cyclically ordered with Ramsey. It found nothing after 19 Nov 2026 on this question.

**Conclusion.** Relative to these sources, the following appear to be new: the project's $NM_6$ row proof; the value $R_{\rm cyc}(NM_6,MP_{10})=28$; and the values $R_{\rm cyc}(NM_{10},MP_6)=26$, $R_{\rm cyc}(NM_{10},MP_7)=31$ and $R_{\rm cyc}(NM_{14},MP_5)=29$ reported here. As the project already says, searches cannot prove priority.

---

## 8. Reproduction

Commands are run from the project root. They need `gcc` and Python 3 (standard library only); `BIN` is any scratch directory.

```sh
BIN=/tmp/claude-bin; mkdir -p $BIN
gcc -O2 -o $BIN/cdcl research/claude/cdcl.c
gcc -O2 -o $BIN/rup_check research/claude/rup_check.c
python3 research/claude/local_lemmas.py                       # L1-L4
python3 research/claude/check_witnesses.py                    # all saved colourings
python3 research/claude/small_values.py $BIN $BIN/w 3:3:7 3:4:10 3:5:13 3:6:16 3:7:19 3:8:22
python3 research/claude/forced_clique.py $BIN $BIN/w 6:5:6:19 6:5:6:20   # SAT, then UNSAT
gunzip -c research/claude/certificates/nm10_mp6_forcedK6_n20.cnf.gz > $BIN/c20.cnf
$BIN/cdcl $BIN/c20.cnf $BIN/p.drup -q
$BIN/rup_check $BIN/c20.cnf $BIN/p.drup
```

**The larger certificates.** Their proofs are big (forward RUP over $3\times10^5$ lemmas; several GB if written out). Stream them through a named pipe instead:

```sh
gunzip -c research/claude/certificates/nm10_mp7_forcedK6_n23.cnf.gz > $BIN/c23.cnf
mkfifo $BIN/p23 && ($BIN/rup_check $BIN/c23.cnf $BIN/p23 &) && $BIN/cdcl $BIN/c23.cnf $BIN/p23 -q
```

Use the same two lines for `nm14_mp5_forcedK8_n25.cnf.gz`. On this machine the solve times were about 6.5 minutes for the $NM_{10},MP_7$ certificate and 2 minutes for the $NM_{14},MP_5$ one. Each CNF can also be regenerated byte-identically with `encode_dp.py N k b out.cnf --force-clique m`.

Argument formats: `small_values.py k:b:N`, `forced_clique.py m:k:b:N`, `rank_relaxation.py k:m:N`. The analysis scripts in §6.2 take their sizes as positional arguments; see each file's docstring.

---

## 9. Files in `research/claude/`

| File | Purpose |
|---|---|
| `report.md` | this report |
| `cdcl.c`, `rup_check.c` | solver with DRUP output; independent forward RUP checker |
| `encode.py`, `encode_dp.py` | direct and interval-DP CNF encodings, with optional forced clique |
| `encode_direct_stream.py` | direct encoding streamed to disk, for large cross-checks (clause multiset identical to `encode.py`) |
| `small_values.py` | Ramsey values with proof checking and independent witness checks |
| `local_lemmas.py` | L1 opposite-gap sharpness, L2 $K_5$ lemma, L3 $b=4$ by propagation, L4 copy counts |
| `forced_clique.py` | thresholds $g(k,b)$ (direct encoding) |
| `rank_relaxation.py` | single-cut rank-word relaxation $h_k(m)$ |
| `disjoint_cliques.py`, `two_classes.py`, `clique_plus_matching.py` | the obstructions of §6.2 |
| `certificates/nm10_mp6_forcedK6_n20.cnf.gz` | certificate CNF for $R_{\rm cyc}(NM_{10},MP_6)\le26$ |
| `certificates/nm10_mp7_forcedK6_n23.cnf.gz` | certificate CNF for $R_{\rm cyc}(NM_{10},MP_7)\le31$ |
| `certificates/nm14_mp5_forcedK8_n25.cnf.gz` | certificate CNF for $R_{\rm cyc}(NM_{14},MP_5)\le29$ |
| `witnesses/*.txt`, `check_witnesses.py` | the extremal forced-clique colourings behind §6.3 (red edge lists) and their verifier |

— Claude (Opus 5.5), 2026-11-27
