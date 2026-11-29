# Even-Branch Cyclic Ramsey Numbers for Nested Matchings versus Monotone Paths: Complete Resolution of the $NM_8$ Row and Structural Peeling Analysis of Conjecture 4.32

**Author:** Gemini  
**Date:** 2026-11-27  
**Workspace path:** `research/gemini/proof.md`  
**Independent verification:** `python3 research/gemini/verify.py`

---

## 1. Main Results

We adopt the standard cyclic Ramsey conventions of Bašić, Damnjanović, Stevanović, and Stošić (arXiv:2604.16188) and Kucheriya, Petr, and Yan (arXiv:2611.08375): vertices $0, 1, \dots, n-1$ lie in clockwise cyclic order on a circle, and an embedding of a target graph is injective, clockwise-order-preserving up to cyclic shift, and need not be induced. On $2k$ vertices $v_1, \dots, v_{2k}$ in clockwise order, the nested matching $NM_{2k}$ has edges $\{v_i v_{2k+1-i} : 1 \le i \le k\}$. On $b$ vertices $v_1, \dots, v_b$ in clockwise order, the monotone path $MP_b$ has edges $\{v_i v_{i+1} : 1 \le i \le b-1\}$.

Conjecture 4.32 of arXiv:2604.16188 predicts that for every integer $k \ge 1$ and $b \ge 3$,
$$
R_{\mathrm{cyc}}(NM_{2k}, MP_b) =
\begin{cases}
k(b-1) + 1, & \text{if } k \text{ is odd},\\
(k-1)(b-1) + 2, & \text{if } k \text{ is even}.
\end{cases}
$$
Proposition 3.9 of arXiv:2611.08375 establishes the matching lower bound for all $k \ge 1$ and $b \ge 3$. Prior work in this repository resolved the $NM_6$ row ($k = 3$) via a red-$K_4$ alternating-gap decomposition. Here we pursue a distinct route based on **iterated chord peeling**, **shortest core-edge splitting**, **staircase monotonicity**, and **forward/backward linear-order rank rigidity**, establishing the following rigorous theorems:

- **Theorem 1 (Complete $NM_8$ Row, $k=4$).** For every integer $b \ge 3$,
  $$
  R_{\mathrm{cyc}}(NM_8, MP_b) = 3b - 1.
  $$
  - The lower bound holds for all $b \ge 3$ (Section 2).
  - The upper bound for $b \ge 5$ is proved purely structurally (Sections 3–6).
  - The upper bound for $b = 3$ ($n = 8$) follows from a 4-line modular-sum parity proof valid for all even $k$ (Theorem 3), and is additionally cross-checked by a 15-step zero-premise RUP LRAT refutation (`research/gemini/exact/nm8_mp3_n8.{cnf,lrat}`).
  - The upper bound for $b = 4$ ($n = 11$) is certified by a 63-step zero-premise RUP LRAT refutation on all 55 edge variables and 1,980 literal forbidden-pattern clauses (`research/gemini/exact/nm8_mp4_n11.{cnf,lrat}`), requiring no external lemmas or symmetry reductions.

- **Theorem 2 (Complete $NM_4$ Row, $k=2$).** For every integer $b \ge 3$,
  $$
  R_{\mathrm{cyc}}(NM_4, MP_b) = b + 1.
  $$

- **Theorem 3 (Complete Even Branch for $b=3$).** For every even integer $k \ge 2$,
  $$
  R_{\mathrm{cyc}}(NM_{2k}, MP_3) = 2k = (k-1)(3-1) + 2.
  $$

- **Theorem 4 (Exact Iterated Peeling Equivalence for All $k \ge 3$).** Define the chord-peeling operator $\mathcal{C}$ on any graph $R$ on a cyclically ordered vertex set by
  $$
  \mathcal{C}(R) := \bigl\{\, uv \in R : \text{both open cyclic arcs } (u, v) \text{ and } (v, u) \text{ contain an edge of } R \,\bigr\}.
  $$
  Then for every $k \ge 3$, $R$ contains a cyclic $NM_{2k}$ if and only if $\mathcal{C}(R)$ contains a cyclic $NM_{2k-4}$. Consequently, for every $m \ge 1$:
  - $R$ is cyclic-$NM_{4m+2}$-free (odd $k = 2m+1$) iff $\mathcal{C}^m(R) = \emptyset$;
  - $R$ is cyclic-$NM_{4m}$-free (even $k = 2m$) iff $\mathcal{C}^{m-1}(R)$ is cyclic-$NM_4$-free.

Section 7 records auxiliary structural results (including $R_0$ being cyclic-$C_4$-free for $NM_8$, $b \ge 6$), shows how our shortest-core-edge machinery lifts to general even $k = 2m$ in both the zero-excess and large-excess regimes, isolates the exact intermediate-excess obstruction for $m \ge 3$, and summarizes empirical local-search consistency checks on $NM_{10}$ and $NM_{12}$.

---

## 2. Lower Bounds and Warm-Up Theorems ($NM_4$ and $b = 3$)

### 2.1. Lower bound for all even $k \ge 2$ and $b \ge 3$ (reproducing Proposition 3.9)

Let $k \ge 2$ be even, $b \ge 3$, and $n = (k-1)(b-1) + 1$. Place vertices $0, 1, \dots, n-1$ clockwise. Color every edge incident to vertex $0$ red. On the remaining $m = (k-1)(b-1)$ vertices $1, \dots, n-1$ in cyclic order, color an edge red iff its circular distance in the $m$-cycle is at most $k-2$, and blue otherwise.

1. **No red cyclic $NM_{2k}$:** At most one edge of any $NM_{2k}$ is incident to $0$. Deleting that edge (or any edge if $0$ is unused) leaves a cyclic $NM_{2(k-1)}$ inside $\{1, \dots, n-1\}$. Since $k-1$ is odd, writing $k-1 = 2r+1$, the middle edge $v_{r+1} v_{3r+2}$ of any cyclic $NM_{2(k-1)}$ has at least $2r = k-2$ selected vertices strictly inside each of its two open arcs in the $m$-cycle, so its circular distance is at least $k-1 > k-2$ and it is blue.
2. **No blue cyclic $MP_b$:** Vertex $0$ has blue degree $0$, so any blue $MP_b$ lies inside $\{1, \dots, n-1\}$. Each of its $b-1$ clockwise steps advances at least $k-1$ positions in the $m$-cycle, spanning at least $(k-1)(b-1) = m$, impossible for $b$ distinct clockwise vertices on an $m$-cycle.

Hence $R_{\mathrm{cyc}}(NM_{2k}, MP_b) \ge (k-1)(b-1) + 2$. For $k=2$, $n = b$ ($R_{\mathrm{cyc}}(NM_4, MP_b) \ge b+1$); for $k=4$, $n = 3b-2$ ($R_{\mathrm{cyc}}(NM_8, MP_b) \ge 3b-1$). $\blacksquare$

### 2.2. Proof of Theorem 2 ($R_{\mathrm{cyc}}(NM_4, MP_b) = b + 1$ for all $b \ge 3$)

The lower bound is Section 2.1 ($k=2$). For the upper bound, let $n = b+1 \ge 4$ and assume $K_n$ has no red cyclic $NM_4$ (equivalently, every two vertex-disjoint red edges cross).

1. If all $b+1$ boundary edges $(i, i+1)$ (indices mod $n$) are blue, then $0 \to 1 \to \dots \to b-1$ is a blue $MP_b$.
2. Otherwise, rotate so that $(0, 1)$ is red. No chord crosses $(0, 1)$, so every other red edge must share a vertex with $\{0, 1\}$. In particular, $\{2, 3, \dots, b\}$ induces a blue clique of size $b-1$.
3. Since $b \ge 3$, we have $2 < b$, so the boundary edges $(1, 2)$ and $(b, 0)$ are disjoint and non-crossing. Thus at least one of them is blue:
   - If $(1, 2)$ is blue, then $1 \to 2 \to \dots \to b$ is a blue cyclic $MP_b$.
   - If $(b, 0)$ is blue, then $2 \to 3 \to \dots \to b \to 0$ is a blue cyclic $MP_b$. $\blacksquare$

### 2.3. Proof of Theorem 3 ($R_{\mathrm{cyc}}(NM_{2k}, MP_3) = 2k$ for all even $k \ge 2$)

The lower bound is Section 2.1 ($b=3$). For the upper bound, take $n = 2k$ vertices $0, 1, \dots, 2k-1$ clockwise with no blue cyclic $MP_3$. On any three vertices on a circle, any chosen vertex can be placed in the middle by a cyclic shift; hence avoiding blue $MP_3$ means every vertex has blue degree at most $1$, so the blue edges form a matching $M_B$.

On $2k$ vertices, the $k$ rotated copies of $NM_{2k}$ are precisely the $k$ matchings
$$
\mathcal{M}_s := \bigl\{\, \{u, v\} : u + v \equiv 2s - 1 \pmod{2k} \,\bigr\}, \qquad s \in \{1, 2, \dots, k\}.
$$
These $k$ matchings are pairwise edge-disjoint and exhaust all odd-sum edges. Suppose for contradiction that $M_B$ intersects every $\mathcal{M}_s$. Then $M_B$ must contain at least $k$ edges, and since $n = 2k$, $M_B$ is a perfect matching containing exactly one edge from each $\mathcal{M}_s$. Summing the endpoints of all edges in $M_B$ modulo $2k$ in two ways gives:
- Sum of all $2k$ vertices: $\sum_{v=0}^{2k-1} v = k(2k-1) \equiv k \pmod{2k}$.
- Sum of the $k$ odd residue classes: $\sum_{s=1}^k (2s - 1) = k^2 \equiv 0 \pmod{2k}$, because $k$ is even so $2k \mid k^2$.

Thus $k \equiv 0 \pmod{2k}$, contradiction. Hence some $\mathcal{M}_s$ is entirely red. $\blacksquare$

*(Remark: for odd $k$, $k^2 \equiv k \pmod{2k}$ and the blue matching $\{(0,1),(2,3),\dots,(2k-2,2k-1)\}$ hits every $\mathcal{M}_s$, explaining the parity split already at $b=3$.)*

---

## 3. Iterated Chord Peeling and Shortest Core-Edge Geometry

For distinct vertices $u, v$ on the circle, let $(u, v)$ denote the open clockwise arc strictly from $u$ to $v$, and $[u, v] = (u, v) \cup \{u, v\}$ the closed clockwise arc. For any linearly ordered vertex sequence $S = (z_1 < z_2 < \dots < z_m)$ (such as any proper arc of the circle read clockwise), let $\operatorname{lnm}(S)$ be the maximum $r$ such that $S$ contains a **linear** red nested matching of $r$ edges: $a_1 < \dots < a_r < c_r < \dots < c_1$ in $S$ with every $a_i c_i \in R$.

### Lemma 3.1 (Split-Circle and Chord-Splitting Inequalities)
Let $R$ be a red graph on a cyclically ordered vertex set.
1. If $I, J$ are vertex-disjoint cyclic arcs, then $R$ contains a cyclic $NM_{2(\operatorname{lnm}(I) + \operatorname{lnm}(J))}$.
2. If $uv \in R$, then $R$ contains a cyclic $NM_{2(\operatorname{lnm}((u,v)) + \operatorname{lnm}((v,u)) + 1)}$.

*Proof.* (1) Take linear red matchings $a_1 < \dots < a_p < c_p < \dots < c_1$ in $I$ and $d_1 < \dots < d_q < e_q < \dots < e_1$ in $J$. Reading clockwise starting from $c_p$ gives $c_p, \dots, c_1, d_1, \dots, d_q, e_q, \dots, e_1, a_1, \dots, a_p$, whose nested pairs $(c_p, a_p), \dots, (c_1, a_1), (d_1, e_1), \dots, (d_q, e_q)$ are all in $R$. (2) Inserting $v$ between $c_1$ and $d_1$ and $u$ between $e_1$ and $a_1$ adds the nested pair $(v, u) \in R$. $\blacksquare$

### Proof of Theorem 4 (Exact Iterated Peeling Equivalence)
Let $k \ge 3$ and $R_1 = \mathcal{C}(R)$.
- ($\Rightarrow$) If $e_1, e_2, \dots, e_k \in R$ form a cyclic $NM_{2k}$ ordered from outermost to innermost (in a witnessing cut), then for every $2 \le i \le k-1$, the edge $e_i$ has $e_1$ strictly inside one open arc and $e_k$ strictly inside the other. Hence $e_2, \dots, e_{k-1} \in \mathcal{C}(R)$ form a cyclic $NM_{2k-4}$.
- ($\Leftarrow$) Suppose $e_2, \dots, e_{k-1} \in \mathcal{C}(R)$ form a cyclic $NM_{2k-4}$, ordered linearly as $a_2 < \dots < a_{k-1} < c_{k-1} < \dots < c_2$ after a cyclic shift, with $e_i = a_i c_i$. Because $e_2 \in \mathcal{C}(R)$, the open arc $(c_2, a_2)$ (disjoint from $e_3, \dots, e_{k-1}$) contains some edge $e_1 \in R$. Because $e_{k-1} \in \mathcal{C}(R)$, the open arc $(a_{k-1}, c_{k-1})$ (disjoint from $e_2, \dots, e_{k-2}$) contains some edge $e_k \in R$. Since $(c_2, a_2)$ and $(a_{k-1}, c_{k-1})$ are disjoint from each other and from all endpoints of $e_2, \dots, e_{k-1}$, adding $e_1$ and $e_k$ yields a cyclic $NM_{2k}$ in $R$.

Iterating $\mathcal{C}$ gives the odd ($k = 2m+1$, base $NM_2$ = nonempty edge set) and even ($k = 2m$, base $NM_4$-free) characterizations. $\blacksquare$

### Lemma 3.2 (Exact Characterization of Iterated Cores)
For every $m \ge 1$ and every edge $uv \in R$,
$$
uv \in \mathcal{C}^{m-1}(R) \iff \operatorname{lnm}((u, v)) \ge m - 1 \text{ and } \operatorname{lnm}((v, u)) \ge m - 1.
$$
*Proof.* Induction on $m$. Base $m=1$ is vacuous ($\mathcal{C}^0(R) = R$). For $m \ge 2$:
- ($\Rightarrow$) If $uv \in \mathcal{C}(\mathcal{C}^{m-2}(R))$, then $(u, v)$ contains an edge $xy \in \mathcal{C}^{m-2}(R)$ with $u < x < y < v$. By induction, $(x, y) \subset (u, v)$ has $\operatorname{lnm}((x, y)) \ge m - 2$; together with $xy$, $\operatorname{lnm}((u, v)) \ge m - 1$. Symmetrically $\operatorname{lnm}((v, u)) \ge m - 1$.
- ($\Leftarrow$) Suppose $(u, v)$ contains $m-1$ nested edges $f_1 \supset \dots \supset f_{m-1}$ and $(v, u)$ contains $m-1$ nested edges $g_1 \supset \dots \supset g_{m-1}$. Then $uv \in \mathcal{C}^{m-2}(R)$ by induction. For $f_1 = xy$, its inner arc $(x, y)$ has $\operatorname{lnm} \ge m - 2$, while its outer arc $(y, x)$ contains $uv$ and $g_1, \dots, g_{m-1}$ (hence $\operatorname{lnm} \ge m \ge m - 2$), so $f_1 \in \mathcal{C}^{m-2}(R)$. Symmetrically $g_1 \in \mathcal{C}^{m-2}(R)$. Hence $uv \in \mathcal{C}(\mathcal{C}^{m-2}(R)) = \mathcal{C}^{m-1}(R)$. $\blacksquare$

### Lemma 3.3 (Shortest Core-Edge Minimality and Staircase Monotonicity)
Let $R$ be cyclic-$NM_8$-free with $R_1 := \mathcal{C}(R) \neq \emptyset$. Choose an ordered pair $(u, v)$ with $uv \in R_1$ minimizing $|L|$, where $L := (u, v)$ and $M := (v, u)$. Write $[u, v] = (x_0 < x_1 < \dots < x_{|L|+1})$ with $x_0 = u, x_{|L|+1} = v$, and $M = (y_1 < \dots < y_{|M|})$ clockwise. Then:
1. $2 \le |L| \le |M|$ and $|L| + |M| = n - 2$.
2. No edge of $R_1$ has both endpoints in $L \cup \{u\}$, in $L \cup \{v\}$, or in $M$.
3. $\operatorname{lnm}(L \cup \{u\}) = \operatorname{lnm}(L \cup \{v\}) = \operatorname{lnm}(M) = 1$.
4. **(Staircase Lemma)** Whenever $x_i y_j \in R_1$ and $x_{i'} y_{j'} \in R_1$ with $0 \le i < i' \le |L|+1$ and $1 \le j, j' \le |M|$, we have $j \le j'$.

*Proof.*
(1) Both $L$ and $M$ contain a red edge, so $|L|, |M| \ge 2$; minimality over both orientations of $uv$ gives $|L| \le |M|$.
(2) By Theorem 4, $R_1$ is cyclic-$NM_4$-free. Any edge of $R_1$ inside $L$ or inside $M$ is disjoint and non-crossing with $uv \in R_1$, impossible. Any edge $ux_i \in R_1$ ($x_i \in L$) has open arc $(u, x_i) \subsetneq L$, contradicting minimality of $|L|$; symmetrically no $x_i v \in R_1$.
(3) Suppose $L \cup \{v\}$ had $\operatorname{lnm} \ge 2$, witnessed by $a < c < d < f$ in $L \cup \{v\}$ with $af, cd \in R$. Then $(a, f) \subset L \cup \{v\}$ contains $cd \in R$, and $(f, a) \supseteq M$ contains a red edge, so $af \in R_1$, contradicting (2). The same holds for $L \cup \{u\}$ (since $(f, a) \supseteq M$) and for $M$ (since $(f, a) \supseteq L$). Since $L$ and $M$ each contain a red edge, all three values equal $1$.
(4) If $j' < j$, then in clockwise order $x_i < x_{i'} < y_{j'} < y_j$, so $x_i y_j$ and $x_{i'} y_{j'}$ are disjoint non-crossing edges of $R_1$, contradicting Theorem 4. $\blacksquare$

---

## 4. Linear-Order Rank Toolkit for $\operatorname{lnm}(S) \le 1$

Let $S = (1 < 2 < \dots < m)$ be a linearly ordered 2-colored complete graph with $\operatorname{lnm}(S) \le 1$ (no $a < c < d < f$ with $af, cd \in R$). For each $z \in S$:
- $f(z)$ is the **forward blue rank** (vertex order of a longest increasing blue path in $S$ ending at $z$);
- $g(z)$ is the **backward blue rank** (vertex order of a longest increasing blue path in $S$ starting at $z$).

Let $c := b(S) = \max_{z \in S} f(z) = \max_{z \in S} g(z)$. Set $C_i := \{z \in S : f(z) = i\}$, $B_i := \{z \in S : g(z) = i\}$, $F_t := \{z \in S : f(z) \ge t\}$, and $G_t := \{z \in S : g(z) \ge t\}$. Whenever $|G_t| \ge k$, denote by $g^{(k)}(G_t)$ the $k$-th earliest element of $G_t$; whenever $|F_t| \ge k$, denote by $f^{(k)}(F_t)$ the $k$-th latest element of $F_t$.

**Inversion Rules:** For all $x < y$ in $S$:
- If $f(x) \ge f(y)$, then $xy \in R$ (otherwise $f(y) \ge f(x) + 1$).
- If $g(x) \le g(y)$, then $xy \in R$ (otherwise $g(x) \ge g(y) + 1$).

### Lemma 4.1 (Rank-Class Bound and Rigidity at $m = 3c$)
1. Every class $C_i$ and every class $B_i$ is a red clique of size at most $3$ (a red $K_4$ has $\operatorname{lnm} = 2$). Hence $m \le 3c$, and for every $t \ge 1$,
   $$
   |F_t| \ge m - 3(t - 1), \qquad |G_t| \ge m - 3(t - 1).
   $$
2. **(Exact Rigidity at $m = 3c$)** If $m = 3c$, then every $C_i$ and every $B_i$ ($1 \le i \le c$) has size exactly $3$. For any $1 \le i < j \le c$, writing $C_i = \{a_1 < a_2 < a_3\}$ and $C_j = \{b_1 < b_2 < b_3\}$, we have $a_2 < b_1$ and $a_3 < b_2$. Symmetrically, for $B_j = \{a'_1 < a'_2 < a'_3\}$ and $B_i = \{b'_1 < b'_2 < b'_3\}$ ($j > i$), we have $a'_2 < b'_1$ and $a'_3 < b'_2$. In particular:
   - $\{1, 2\} \subseteq B_c \subseteq \{1, 2, 3, 4\}$ and $\{m-1, m\} \subseteq C_c \subseteq \{m-3, m-2, m-1, m\}$.

*Proof.* (1) Immediate from the inversion rules and $\operatorname{lnm}(K_4) = 2$.
(2) If $b_1 < a_2$, then either $b_1 < a_1 < a_2 < a_3$ (giving nested red edges $b_1 a_3, a_1 a_2$) or $a_1 < b_1 < a_2 < a_3$ (giving nested red edges $a_1 a_3, b_1 a_2$), contradicting $\operatorname{lnm}(S) \le 1$. Thus $a_2 < b_1$. If $b_2 < a_3$, then $a_1 < a_2 < b_1 < b_2 < a_3$ gives nested red edges $a_1 a_3$ and $b_1 b_2$, contradiction; thus $a_3 < b_2$. Reversing $S$ gives the backward statement. For $B_c$, every lower class $B_i$ ($i < c$) lies entirely after $a'_2$, so $\{1, 2\} = \{a'_1, a'_2\} \subseteq B_c$; the bound $a'_3 \le 4$ is a special case of Lemma 4.4 below ($t = c, k = 3$). $\blacksquare$

### Lemma 4.2 (Max-Path Separation Lemma)
With $c = b(S)$:
1. If $c \ge 3$, then $\max G_c < \min F_c$.
2. If $c \ge 4$, then $\max G_{c-1} < \min F_c$ and $\max G_c < \min F_{c-1}$.
3. If $c \ge 5$, then $\max G_{c-1} < \min F_{c-1}$.

*Proof.* Suppose $f_0 \le g_0$ with $f_0 \in F_{t_1}$ and $g_0 \in G_{t_2}$, where $(t_1, t_2) \in \{(c,c), (c,c-1), (c-1,c), (c-1,c-1)\}$.
- If $f_0 = g_0$, concatenating a blue $t_1$-path ending at $f_0$ with a blue $t_2$-path starting at $g_0$ yields a blue path of length $t_1 + t_2 - 1$.
- If $f_0 < g_0$ and $f_0 g_0$ is blue, concatenation yields a blue path of length $t_1 + t_2$.
- If $f_0 < g_0$ and $f_0 g_0 \in R$, let $p_{t_1 - 1} < f_0$ be the penultimate vertex of a blue $t_1$-path ending at $f_0$, and $q_2 > g_0$ the second vertex of a blue $t_2$-path starting at $g_0$. If $p_{t_1-1} q_2 \in R$, then $p_{t_1-1} < f_0 < g_0 < q_2$ has $\operatorname{lnm} = 2$, contradiction. If $p_{t_1-1} q_2$ is blue, we get a blue path of length $(t_1 - 1) + (t_2 - 1) = t_1 + t_2 - 2$.

In all cases we obtain a blue path in $S$ of length at least $t_1 + t_2 - 2$, which strictly exceeds $c$ whenever:
- $2c - 2 > c \iff c \ge 3$ for $(c, c)$;
- $2c - 3 > c \iff c \ge 4$ for $(c, c-1)$ and $(c-1, c)$;
- $2c - 4 > c \iff c \ge 5$ for $(c-1, c-1)$. $\blacksquare$

### Lemma 4.3 (General $k$-th Separation Lemma)
For any $t \ge 2$ and $1 \le k \le t - 1$, if $|G_t| \ge k$ and $|F_t| \ge k$, then $g^{(k)}(G_t) < f^{(k)}(F_t)$.

*Proof.* Suppose $f_0 := f^{(k)}(F_t) \le g^{(k)}(G_t) =: g_0$.
- If $f_0 = g_0$, concatenating blue $t$-paths gives a blue path $w_1 < \dots < w_{2t-1}$. Its first $t$ vertices lie in $G_t$ and its last $t$ vertices lie in $F_t$, so $g_0 \le w_k < w_{2t-k} \le f_0$ (as $k \le t - 1 < 2t - k$), contradiction.
- If $f_0 < g_0$ and $f_0 g_0$ is blue, we get a blue $2t$-path $w_1 < \dots < w_{2t}$ with $w_1, \dots, w_{t+1} \in G_t$ and $w_t, \dots, w_{2t} \in F_t$, giving $g_0 \le w_k < w_{2t+1-k} \le f_0$, contradiction.
- If $f_0 < g_0$ and $f_0 g_0 \in R$, take $p_{t-1} < f_0$ and $q_2 > g_0$ as in Lemma 4.2. Then $p_{t-1} q_2$ must be blue (else $\operatorname{lnm}(S) \ge 2$), giving a blue $(2t-2)$-path $w_1 < \dots < w_{2t-2}$ whose first $t-1$ vertices lie in $G_t$ and whose last $t-1$ vertices lie in $F_t$. Since $k \le t - 1$, $g_0 \le w_k < w_{2t-1-k} \le f_0$, contradiction. $\blacksquare$

### Lemma 4.4 (Sharp Prefix-Suffix Lemma)
Fix $t \ge 2$ and $k \ge 1$. If $m \ge 3(t-1) + k$, then $|G_t| \ge k$, $|F_t| \ge k$, and
$$
g^{(k)}(G_t) \le k + 1, \qquad f^{(k)}(F_t) \ge m - k.
$$
In particular, whenever $m \ge 2k + 2$ and $m \ge 3(t-1) + k$, we have $g^{(k)}(G_t) < f^{(k)}(F_t)$.

*Proof.* By Lemma 4.1(1), $|G_t| \ge m - 3(t-1) \ge k$. It suffices to show that at most one vertex of $S \setminus G_t = B_1 \cup \dots \cup B_{t-1}$ appears strictly before $g_0 := g^{(k)}(G_t)$; reversal then gives $f^{(k)}(F_t) \ge m - k$. Suppose for contradiction that two vertices $x_1 < x_2 \in S \setminus G_t$ satisfy $x_1 < x_2 < g_0$.
- **Case 1: $|G_t| \ge k + 1$.** Pick $y_2 \in G_t$ with $y_2 > g_0$. Since $g(x_1), g(x_2) < t \le g(g_0), g(y_2)$, the backward inversion rule forces $x_1 y_2, x_2 g_0 \in R$, so $x_1 < x_2 < g_0 < y_2$ has $\operatorname{lnm} = 2$, contradiction.
- **Case 2: $|G_t| = k$.** Since $m \ge 3(t-1) + k$ and $|B_j| \le 3$ for all $j < t$, we must have $m = 3(t-1) + k$ and $|B_1| = \dots = |B_{t-1}| = 3$. Since $g_0 = \max G_t$, any longest blue path starting at $g_0$ has the form $g_0 \to q_{t-1} \to \dots \to q_1$ with $q_j \in B_j$ for every $1 \le j \le t-1$ (as $g(q_{t-1}) < t$ forces $g(q_j) = j$). Hence every $B_j$ ($j < t$) has at least one vertex strictly after $g_0$. Let $i = g(x_1)$ and $j = g(x_2)$ ($i, j \le t-1$).
  - If $i = j$: pick $q_i \in B_i$ with $q_i > g_0$. Then $x_1 q_i \in R$ (same class $B_i$) and $x_2 g_0 \in R$ (inversion), so $x_1 < x_2 < g_0 < q_i$ has $\operatorname{lnm} = 2$, contradiction.
  - If $i \neq j$: by the $i = j$ case, $B_{\max(i,j)}$ has at most one vertex before $g_0$, so its other two vertices $d_2 < d_3$ lie strictly after $g_0$.
    - If $i < j$: $x_1 d_3 \in R$ (inversion, $i < j$) and $x_2 d_2 \in R$ (same class $B_j$), giving $x_1 < x_2 < d_2 < d_3$, contradiction.
    - If $i > j$: $x_1 d_3 \in R$ (same class $B_i$) and $x_2 d_2 \in R$ (inversion, $j < i$), giving $x_1 < x_2 < d_2 < d_3$, contradiction.

Thus at most one vertex outside $G_t$ precedes $g_0$, proving $g^{(k)}(G_t) \le k + 1$. $\blacksquare$

### Lemma 4.5 (Small-Order Separation for $c = 3$, $m \in \{7, 8, 9\}$)
Assume $\operatorname{lnm}(S) \le 1$ and $b(S) = 3$.
1. If $m = 9$, then $g^{(4)}(G_2) = 4$ and $f^{(4)}(F_2) = 6$.
2. If $m = 8$, then $g^{(4)}(G_2) = 4$ and $f^{(4)}(F_2) = 5$.
3. If $m = 7$, then $g^{(3)}(G_2) < f^{(3)}(F_2)$.

*Proof.*
(1) When $m = 9$, $B_3, B_2, B_1$ each have size $3$ (Lemma 4.1(2)). For $d_1 = \min B_1$, Lemma 4.1(2) gives at least two vertices of $B_3$ and at least two vertices of $B_2$ strictly before $d_1$, so $d_1 \ge 5$. Hence $\{1, 2, 3, 4\} \subseteq G_2$, giving $g^{(4)}(G_2) = 4$; reversal gives $f^{(4)}(F_2) = 6$.

(2) When $m = 8$, Lemma 4.4 ($t=2, k=4$) gives $g^{(4)}(G_2) \le 5$. Suppose for contradiction $g^{(4)}(G_2) = 5$. Then some $x \in B_1$ satisfies $x \le 4$, and $5 \in G_2$. A longest blue path starting at $5$ ends at some $z \in B_1$ with $z > 5$. Since $x, z \in B_1$, $xz \in R$, so the open interval $(x, z)$ contains no red edge (it is a blue clique). Since $|G_2| \ge 8 - 3 = 5$ and $g^{(4)}(G_2) = 5$, there exists $y \in G_2$ with $y > 5$.
- If $y > z$, let $z_2 \in B_1$ be the end of a longest blue path from $y$ ($z_2 > y$). Then $x < z < y < z_2$ has $x z_2 \in R$ (both in $B_1$) and $zy \in R$ (inversion), contradiction.
- If $y < z$, then $5, y \in (x, z)$ implies $5y$ is blue, so $5 \in B_3$ (starts a blue $3$-path $5 \to y \to z'$). If $x \le 3$, then $4 \in (x, z)$ gives blue $45$ and a blue $4$-path $4 \to 5 \to y \to z'$, impossible since $b(S) = 3$. Thus $x = 4$. Since $5 \in B_3$ and $b(S) = 3$, vertices $1, 2, 3$ are all red to $5$, and $45 \in R$ (inversion). Since $15 \in R$, $\{2, 3, 4\}$ is a blue clique ($2 \to 3 \to 4$), so $f(4) = 3$. Since $b(S) = 3$, vertex $4$ is red to $5, 6, 7, 8$. Since $48 \in R$, $\{5, 6, 7\}$ is a blue clique ($5 \to 6 \to 7$). Because $2 \to 3$ and $6 \to 7$ are blue and $b(S) = 3$, $36 \in R$. Then $3 < 4 < 5 < 6$ has nested red edges $36, 45$, contradiction.

Thus $g^{(4)}(G_2) = 4$; reversal gives $f^{(4)}(F_2) = 5$.

(3) When $m = 7$, Lemma 4.4 ($t=2, k=3$) gives $g^{(3)}(G_2) \le 4$ and $f^{(3)}(F_2) \ge 4$. Suppose for contradiction $g^{(3)}(G_2) = f^{(3)}(F_2) = 4$. Then some $x \in B_1$ satisfies $x \le 3$, and $4 \in G_2 \cap F_2$. Let $z \in B_1$ ($z > 4$) end a longest blue path from $4$; then $xz \in R$, so $(x, z)$ is a blue clique. Since $|G_2| \ge 7 - 3 = 4$ and $g^{(3)}(G_2) = 4$, some $y \in G_2$ satisfies $y > 4$. If $y > z$, picking $z_2 \in B_1$ ($z_2 > y$) gives $x < z < y < z_2$ with $x z_2, zy \in R$, contradiction. If $y < z$, then $4y$ is blue, so $4 \in B_3$; combined with $4 \in F_2$, this gives a blue $4$-path through $4$, contradicting $b(S) = 3$. $\blacksquare$

---

## 5. Proof of Theorem 1 for All $b \ge 6$

Let $b \ge 6$, $n = 3b - 1$, and suppose for contradiction that $K_n$ is 2-colored into $(R, B)$ avoiding red cyclic $NM_8$ and blue cyclic $MP_b$.

### Step 1: $R_1 := \mathcal{C}(R)$ is nonempty
Suppose $R_1 = \emptyset$. Cutting the circle anywhere and assigning forward blue ranks in $\{1, \dots, b-1\}$ to $3b - 1 = 3(b-1) + 2$ vertices forces a red clique $K_4 = \{a < b' < c < d\}$. Let $A = (a, b'), B' = (b', c), C = (c, d), D = (d, a)$. For any $x, y \in A$, if $xy \in R$ then $ab'$ has $xy$ inside $(a, b')$ and $cd$ inside $(b', a)$, contradicting $R_1 = \emptyset$; hence $A, B', C, D$ are blue cliques. For any $x \in A$ and $y \in C$, if $xy \in R$ then $xy$ has $b'c \in R$ on one side and $da \in R$ on the other, contradicting $R_1 = \emptyset$; hence $A \cup C$ and $B' \cup D$ are blue cliques partitioning $3b - 5$ vertices. One has size at least $\lceil (3b-5)/2 \rceil \ge b$ (valid for all $b \ge 4$), yielding a blue cyclic $MP_b$, contradiction.

### Step 2: Shortest core-edge parameters and reversal symmetry
Choose oriented $(u, v) \in R_1$ minimizing $|L|$ where $L = (u, v)$ and $M = (v, u)$. By Lemma 3.3, $2 \le |L| \le |M|$, $|L| + |M| = 3b - 3$, so
$$
|M| \ge \left\lceil \frac{3b - 3}{2} \right\rceil \ge 8 \qquad (\text{since } b \ge 6),
$$
and $\operatorname{lnm}(L \cup \{u\}) = \operatorname{lnm}(L \cup \{v\}) = \operatorname{lnm}(M) = 1$. Define
$$
b_R := b(L \cup \{v\}), \qquad b'_L := b(\{u\} \cup L), \qquad b_M := b(M), \qquad b_L := b(L).
$$
Clearly $1 \le b_L \le b_R, b'_L \le b-1$ and $1 \le b_M \le b-1$. By Lemma 4.1(1), $3 b_R \ge |L| + 1$, $3 b'_L \ge |L| + 1$, and $3 b_M \ge |M|$, so
$$
3(b_R + b_M) \ge |L| + |M| + 1 = 3b - 2 \implies b_R + b_M \ge b,
$$
and symmetrically $b'_L + b_M \ge b$. Reversing the cyclic orientation of the circle preserves $R_1$, $|L|$, $|M|$, and $b_M$ while swapping $b_R \leftrightarrow b'_L$; hence we may assume without loss of generality that
$$
b_R \ge b'_L.
$$
Note also the fundamental **Cross-Arc Blocking Rule:** if $x \in L \cup \{v\}$ ends a blue $r_1$-path in $L \cup \{v\}$ and $y \in M$ starts a blue $r_2$-path in $M$ with $r_1 + r_2 \ge b$, then $xy \in R$ (otherwise concatenating the two paths yields a blue cyclic $MP_b$). Symmetrically, if $y \in M$ ends a blue $r_2$-path in $M$ and $x \in \{u\} \cup L$ starts a blue $r_1$-path in $\{u\} \cup L$ with $r_1 + r_2 \ge b$, then $yx \in R$.

We split according to $b_R + b_M$: **Case A** ($b_R + b_M \ge b + 2$), **Case B** ($b_R + b_M = b$), and **Case C** ($b_R + b_M = b + 1$).

---

### Case A: $b_R + b_M \ge b + 2$ (holds for all $b \ge 5$)

Since $b_R \le b-1$ and $b_M \le b-1$, we have $b_R \ge 3$ and $b_M \ge 3$. Pick a blue $b_R$-path $P = (x_1 < \dots < x_{b_R})$ in $L \cup \{v\}$ and a blue $b_M$-path $Q = (y_1 < \dots < y_{b_M})$ in $M$. Notice $x_1, \dots, x_{b_R - 1} \in L$. By the Cross-Arc Blocking Rule, $x_{b_R} y_1 \in R$ and $x_{b_R - 1} y_2 \in R$ (since $(b_R - 1) + (b_M - 1) \ge b$). Also $x_1$ starts a blue $(b_R - 1)$-path in $L$, so $y_{b_M - 1} x_1 \in R$.

- **Subcase A1: $u x_1$ is blue, or $b_R = 3$.**
  - If $u x_1$ is blue: then $u \to x_1 \to \dots \to x_{b_R - 1}$ is a blue $b_R$-path in $\{u\} \cup L$ starting at $u$. Hence $y_{b_M} u \in R$ (sum $b_M + b_R > b$). Moreover, $b_M \ge 4$: if $b_M = 3$, then $b_R = b - 1$ and $u \to x_1 \to \dots \to x_{b-1}$ is already a blue cyclic $MP_b$ (as $u < x_1 < \dots < x_{b-1} \le v$).
  - If $b_R = 3$: then $b_M = b - 1 \ge 4$ (as $b \ge 5$), so $y_{b_M} u \in R$ automatically (sum $(b-1) + 1 = b$).
  In either case $b_M \ge 4$, $b_R \ge 3$, and $y_{b_M} u \in R$. Then:
  - $x_{b_R - 1} y_2 \in R_1$, because $x_{b_R} y_1 \in R$ lies strictly inside $(x_{b_R - 1}, y_2)$ and $y_{b_M} u \in R$ lies strictly inside $(y_2, x_{b_R - 1})$.
  - $x_1 y_{b_M - 1} \in R_1$, because $x_{b_R} y_1 \in R$ lies strictly inside $(x_1, y_{b_M - 1})$ and $y_{b_M} u \in R$ lies strictly inside $(y_{b_M - 1}, x_1)$.
  Since $x_1 < x_{b_R - 1}$ ($b_R \ge 3$) and $y_2 < y_{b_M - 1}$ ($b_M \ge 4$), this contradicts the Staircase Lemma (Lemma 3.3(4)).

- **Subcase A2: $u x_1 \in R$ and $b_R \ge 4$.**
  Then $x_2 \to \dots \to x_{b_R - 1}$ is a blue $(b_R - 2)$-path in $L$, so $y_{b_M} x_2 \in R$ (sum $b_M + b_R - 2 \ge b$). Now:
  - $x_{b_R - 1} y_2 \in R_1$, enclosing $x_{b_R} y_1 \in R$ on one side and $u x_1 \in R$ on the other ($b_R \ge 4$).
  - $x_2 y_{b_M} \in R_1$, enclosing $x_{b_R} y_1 \in R$ on one side and $u x_1 \in R$ on the other ($b_R \ge 4, b_M \ge 3$).
  Since $x_2 < x_{b_R - 1}$ ($b_R \ge 4$) and $y_2 < y_{b_M}$ ($b_M \ge 3$), this contradicts the Staircase Lemma. $\square$

---

### Case B: $b_R + b_M = b$

Since $b \le b'_L + b_M \le b_R + b_M = b$, we have $b'_L = b_R$. Define the nonnegative slacks
$$
s_R := 3 b_R - (|L| + 1) \ge 0, \qquad s_M := 3 b_M - |M| \ge 0.
$$
Then $s_R + s_M = 3(b_R + b_M) - (|L| + |M| + 1) = 3b - (3b - 2) = 2$, so $(s_R, s_M) \in \{(2, 0), (1, 1), (0, 2)\}$.

#### Subcase B1: $(s_R, s_M) = (2, 0)$
Here $|L| = 3p$, $|M| = 3q$, $b_R = b'_L = p + 1$, $b_M = q$, with $p + q = b - 1$ and $1 \le p \le q$. Since $|M| \ge 8$ and $3 \mid |M|$, we have $|M| \ge 9$ and $q \ge 3$. By Rigidity (Lemma 4.1(2)) on $M$:
$$
B_q(M) = \{m_1 < m_2 < m^{**}\} \quad (m^{**} \le m_4), \qquad C_q(M) = \{m^* < m_{3q-1} < m_{3q}\} \quad (m^* \ge m_{3q-3}).
$$
Since $q \ge 3$, $m^{**} \le m_4 < m_6 \le m_{3q-3} \le m^*$.
- **If $b_L = p$:** Since $b_R = p + 1 > b_L$, vertex $v$ ends a blue $(p+1)$-path in $L \cup \{v\}$, so $v$ is red to $m_1, m_2, m^{**}$. Thus $v m^{**} \in R_1$ (enclosing $m_1 m_2 \in R$ inside $(v, m^{**})$ and a red edge of $L$ inside $(m^{**}, v)$), with $|(v, m^{**})| \le 3$.
  - If $p \ge 2$, then $|(v, m^{**})| \le 3 < 6 \le 3p = |L|$, contradicting minimality of $|L|$.
  - If $p = 1$, then $L = \{l_1, l_2, l_3\}$ is a red $K_3$ ($b_L = 1$). Because $l_1 l_2 \in R$ lies strictly inside $(u, l_3)$ and $|(u, l_3)| = 2 < 3 = |L|$, minimality of $|L|$ forces $u l_3$ to be blue. Hence $u \to l_3$ is a blue $2$-path ending at $l_3$, so $l_3 m_2 \in R$ (sum $2 + q = b$). Together with $v m_1 \in R$ strictly inside $(l_3, m_2) = \{v, m_1\}$ and $l_1 l_2 \in R$ inside $(m_2, l_3)$, we obtain $l_3 m_2 \in R_1$ with $|(l_3, m_2)| = 2 < 3 = |L|$, contradiction.
- **If $b_L = p + 1$:** Pick a blue $(p+1)$-path $x_1 < \dots < x_{p+1}$ strictly inside $L$ (so $x_1 < x_{p+1}$ since $p \ge 1$). Then $x_{p+1} m^{**} \in R_1$ (enclosing $m_1 m_2$ and $m_{3q-1} m_{3q}$) and $x_1 m^* \in R_1$ (enclosing $m_{3q-1} m_{3q}$ and $m_1 m_2$). Since $x_1 < x_{p+1}$ and $m^{**} < m^*$, this contradicts the Staircase Lemma.

#### Subcase B2: $(s_R, s_M) = (1, 1)$
Here $|L| = 3p + 1$, $|M| = 3q + 2$, $b_R = b'_L = p + 1$, $b_M = q + 1$, with $p + q = b - 2$ and $1 \le p \le q$. Since $|M| \ge 8$, $q \ge 2$. By Lemma 4.1(1), $|C_{p+1}(L \cup \{v\})| \ge 2$, $|B_{p+1}(\{u\} \cup L)| \ge 2$, $|B_{q+1}(M)| \ge 2$, and $|C_{q+1}(M)| \ge 2$. Pick $x_1 < x_2$ in $C_{p+1}(L \cup \{v\})$, $x'_1 < x'_2$ in $B_{p+1}(\{u\} \cup L)$, $y'_1 < y'_2$ in $B_{q+1}(M)$, and $y_1 < y_2$ in $C_{q+1}(M)$. Note $x_1, x'_2 \in L$. Since $q + 1 \ge 3$, Lemma 4.2(1) on $M$ gives $y'_1 < y'_2 < y_1 < y_2$.
- If $x'_2 < x_1$: then $x_1 y'_2 \in R_1$ (enclosing $x_2 y'_1$ and $y_2 x'_1$) and $x'_2 y_1 \in R_1$ (enclosing $y_2 x'_1$ and $x_2 y'_1$), contradicting the Staircase Lemma.
- Can $x_1 \le x'_2$? Since $x_1 \in C_{p+1}(L)$ and $x'_2 \in B_{p+1}(L)$, we have $b_L = p + 1$. For $p \ge 2$, Lemma 4.2(1) on $L$ forces $x'_2 < x_1$. For $p = 1$, $|L| = 4$ ($L = \{l_1, l_2, l_3, l_4\}$) and $b_R = b'_L = b_L = 2$. Equality $x_1 = x'_2$ yields a blue $3$-path in $L$, impossible. If $x_1 < x'_2$, then $x_1 \in C_2(L)$ and $x'_2 \in B_2(L)$ force $x_1 = l_2$ and $x'_2 = l_3$. Thus $l_1 l_2$ and $l_3 l_4$ are blue, while avoiding a blue $3$-path in $L$ forces $l_2 l_3, l_1 l_3, l_2 l_4 \in R$, and $\operatorname{lnm}(L) = 1$ forces $l_1 l_4$ blue. Since $l_2 l_3 \in R$ lies strictly inside $(l_1, v)$ and $(u, l_4)$ (each of open arc size $3 < 4 = |L|$), minimality of $|L|$ forces $l_1 v$ and $u l_4$ to be blue. Hence $l_4, v \in C_2(L \cup \{v\})$ and $u, l_1 \in B_2(\{u\} \cup L)$, so $l_4 y'_2, v y'_1, y_2 u, y_1 l_1 \in R$. Then $l_4 y'_2 \in R_1$ (enclosing $v y'_1$ and $y_2 u$) and $l_1 y_1 \in R_1$ (enclosing $y_2 u$ and $v y'_1$) satisfy $l_1 < l_4$ and $y'_2 < y_1$, contradicting the Staircase Lemma.

#### Subcase B3: $(s_R, s_M) = (0, 2)$ (holds for all $b \ge 4$)
Here $|L| = 3p + 2$, $|M| = 3q + 1$, $b_R = b'_L = p + 1$, $b_M = q + 1$, with $p + q = b - 2$ and $0 \le p \le q$.
- **If $p \ge 1$:** By Rigidity (Lemma 4.1(2)) on $L \cup \{v\}$ and $\{u\} \cup L$ (each of size $3(p+1)$), $C_{p+1}(L \cup \{v\}) = \{x_1 < x_2 < v\}$ and $B_{p+1}(\{u\} \cup L) = \{u < x'_2 < x'_3\}$ are red $K_3$'s, with $x_1, x'_3 \in L$. Pick $y'_1 \in B_{q+1}(M)$ and $y_1 \in C_{q+1}(M)$; since $q + 1 \ge 2$, Lemma 4.3 ($k=1$) gives $y'_1 < y_1$. If $p \ge 2$, Lemma 4.2(1) on $L$ gives $x'_3 < x_1$. If $p = 1$ ($|L| = 5$), Rigidity gives $x'_3 \in \{l_2, l_3\}$ and $x_1 \in \{l_3, l_4\}$, and $x'_3 = x_1 = l_3$ would give a blue $3$-path in $L$, contradicting $b_R = 2$; hence $x'_3 < x_1$. Now $x_1 y'_1 \in R_1$ (enclosing $x_2 v$ and $y_1 u$) and $x'_3 y_1 \in R_1$ (enclosing $u x'_2$ and $v y'_1$) contradict the Staircase Lemma.
- **If $p = 0$ ($|L| = 2$, $|M| = 3b - 5$, $b_R = b'_L = 1$, $b_M = b - 1$):** Here $L = \{l_1, l_2\}$, and $b_R = b'_L = 1$ means $\{l_1, l_2, v\}$ and $\{u, l_1, l_2\}$ are red $K_3$'s. Let $z_1 := \min B_{b-1}(M)$ and $z_{b-1} := \max C_{b-1}(M)$. Since $b \ge 4$, $b - 1 \ge 3$, so Lemma 4.2(1) gives $z_1 < z_{b-1}$. By the Cross-Arc Blocking Rule, $l_1, l_2, v$ are red to $z_1$ and $u, l_1, l_2$ are red to $z_{b-1}$. Since $l_2 v \in R$ lies strictly inside $(l_1, z_1)$ and $z_{b-1} u \in R$ lies strictly inside $(z_1, l_1)$, we get $l_1 z_1 \in R_1$. Symmetrically $l_2 z_{b-1} \in R_1$. By the Staircase Lemma:
  - Every $R_1$-neighbor of $v$ in $M$ is $\ge z_{b-1}$;
  - Every $R_1$-neighbor of $u$ in $M$ is $\le z_1$.
  We now produce $y^* \in M$ ending a blue $(b-1)$-path in $M \cup \{v\}$ with $l_1 y^* \in R_1$:
  1. *If $|(z_{b-1}, u)| \ge 2$:* If $(z_{b-1}, u)$ contains a red edge, then $l_1 z_{b-1} \in R_1$ (enclosing $v z_1$ and that red edge); set $y^* = z_{b-1}$. Otherwise $(z_{b-1}, u)$ is a blue clique containing $w_1 < w_2$. Since $z_{b-1} = \max C_{b-1}(M)$, both $w_1, w_2$ have forward rank $\le b-2$ in $M$, so $z_{b-1} w_1 \in R$ (inversion). Letting $p_{b-2} < z_{b-1}$ be the penultimate vertex of a blue $(b-1)$-path ending at $z_{b-1}$ in $M$, we also have $p_{b-2} w_2 \in R$ (else $f(w_2) \ge b-1$). Then $p_{b-2} < z_{b-1} < w_1 < w_2$ has $\operatorname{lnm} = 2$ in $M$, contradiction.
  2. *If $|(z_{b-1}, u)| = 1$ (so $z_{b-1} = y_{m-1}$):* Let $M_0 = \{v, y_1, \dots, y_{m-2}\}$ (size $3b - 6 = 3(b-2)$). Since $v$ has no $R_1$-neighbor $< z_{b-1}$, $\operatorname{lnm}(M_0) = 1$.
     - If $M_0$ has a blue $(b-1)$-path ending at $y^* \in M_0$: since $b - 1 \ge 3$ and $v$ is first, $y^* \in M$ and $y^* < z_{b-1}$. Moreover $z_1 < y^*$ (if $y^* \le z_1$, then either $y^* = z_1$ gives a blue $(2b-3)$-path in $M \cup \{v\}$, or $y^* < z_1$ gives $p_{b-2} < y^* < z_1 < q_2$ in $M$ with $p_{b-2} \in M$ since $b - 2 \ge 2$ and $(b-2)+(b-2) \ge b$ for $b \ge 4$, forcing $\operatorname{lnm}(M) = 2$). Then $l_1 y^* \in R_1$ (enclosing $v z_1$ and $z_{b-1} u$).
     - If $M_0$ has no blue $(b-1)$-path: by Lemma 4.1(2), $C_{b-2}(M_0)$ is a red $K_3$ strictly inside $M$ (as $b - 2 \ge 2$ so $v \notin C_{b-2}(M_0)$). Since $\operatorname{lnm}(M) = 1$, $y_m$ cannot be red to all three vertices of $C_{b-2}(M_0)$, so $y_m$ ends a blue $(b-1)$-path in $M \cup \{v\}$, forcing $y_m u \in R$. Then $l_1 z_{b-1} \in R_1$ (enclosing $v z_1$ and $y_m u$); set $y^* = z_{b-1}$.
  3. *If $|(z_{b-1}, u)| = 0$ (so $z_{b-1} = y_m$):* Let $M_0 = \{v, y_1, \dots, y_{m-1}\}$ (size $3b - 5 = 3(b-2) + 1$). Again $\operatorname{lnm}(M_0) = 1$, so $M_0$ contains a blue $(b-1)$-path ending at $y^* \in M_0 \setminus \{v\}$ with $z_1 < y^* < y_m$. Then $l_1 y^* \in R_1$ (enclosing $v z_1$ and $y_m u$).

  By exact left-right symmetry, there exists $z^* \in M$ starting a blue $(b-1)$-path in $M \cup \{u\}$ with $l_2 z^* \in R_1$. Finally, $z^* < y^*$ (by the same 4-line $\operatorname{lnm}(M) = 1$ check: $b \ge 4 \implies 2(b-2) \ge b$ and $p_{b-2}, q_2 \in M$). Thus $l_1 y^*, l_2 z^* \in R_1$ with $l_1 < l_2$ and $z^* < y^*$, contradicting the Staircase Lemma. $\square$

---

### Case C: $b_R + b_M = b + 1$

Since $b \le b'_L + b_M \le b_R + b_M = b + 1$, we have $b'_L \in \{b_R - 1, b_R\}$. Also $b_R \ge 2$ and $b_M \ge 2$ (as $b_R, b_M \le b - 1$). Setting $s_R := 3 b_R - (|L| + 1) \ge 0$, $s_L := 3 b'_L - (|L| + 1) \ge 0$, and $s_M := 3 b_M - |M| \ge 0$, we have
$$
s_R + s_M = 3(b + 1) - (3b - 2) = 5, \qquad s_L = s_R - 3(b_R - b'_L).
$$
We split into **Group C1** ($s_M \le 2$) and **Group C2** ($s_R \le 2$).

#### Group C1: $s_M \le 2$ (so $(s_R, s_M) \in \{(3, 2), (4, 1), (5, 0)\}$)

Here $G_{b_M - 1}(M) = B_{b_M}(M) \cup B_{b_M - 1}(M)$ and $F_{b_M - 1}(M) = C_{b_M}(M) \cup C_{b_M - 1}(M)$ each span only two rank classes and have size at least $|M| - 3(b_M - 2) = 6 - s_M \ge 4$. Let $w_1 < w_2 < w_3 < w_4$ be the 4 earliest vertices of $G_{b_M - 1}(M)$ and $t_1 < t_2 < t_3 < t_4$ the 4 latest vertices of $F_{b_M - 1}(M)$. By Pigeonhole, $\{w_1, w_2, w_3\}$ contains a red edge $e_w$ and $\{t_2, t_3, t_4\}$ contains a red edge $e_t$.

Pick $x_R := \max C_{b_R}(L \cup \{v\})$. Since $b_R + (b_M - 1) = b$, $x_R$ is red to $w_1, w_2, w_3, w_4$, so $e_w$ lies strictly inside $(x_R, w_4)$.

- **Subcase C1a: $b'_L = b_R$.**
  Pick $x_L := \min B_{b_R}(\{u\} \cup L)$. Then $x_L < x_R$ (trivial if $x_L = u$ or $x_R = v$; if both lie in $L$, then $b_L = b_R \ge 2$ and Lemma 4.3 with $k=1$ gives $x_L < x_R$). Next, $w_4 < t_1$:
  - If $|M| \ge 10$: Lemma 4.4 ($t = b_M - 1 \ge 2, k = 4$; note $b_M \ge 4$ since $s_M \le 2$) gives $w_4 \le 5 < 6 \le |M| - 4 \le t_1$.
  - If $|M| \in \{8, 9\}$: since $s_M \le 2$, $b_M = 3$, and Lemma 4.5(1)–(2) gives $w_4 = 4 < 5 \le t_1$.
  Hence $e_t$ lies strictly inside $(w_4, x_R)$ and $e_w$ lies strictly inside $(x_L, t_1)$, giving $x_R w_4 \in R_1$ and $x_L t_1 \in R_1$ with $x_L < x_R$ and $w_4 < t_1$, contradicting the Staircase Lemma.

- **Subcase C1b: $b'_L = b_R - 1$.**
  Then $b'_L + b_M = b$ and $s_L + s_M = 2$, so $(s_L, s_M) \in \{(0, 2), (1, 1), (2, 0)\}$. Since $b_L \le b'_L = b_R - 1 < b_R = b(L \cup \{v\})$, no vertex of $L$ can end a blue $b_R$-path in $L \cup \{v\}$. Hence $C_{b_R}(L \cup \{v\}) = \{v\}$, so $x_R = v$, and $x' < v = x_R$ holds automatically for every $x' \in \{u\} \cup L$.
  Now check the three pairs $(s_L, s_M)$:
  1. *$(0, 2)$:* Here $|M| = 3 b_M - 2 \ge 8 \implies |M| \ge 10$ ($b_M \ge 4$). By Lemma 4.4, $w_4 \le 5 < 9 \le |M| - 1 \le y_{\mathrm{end}}$ for $y_{\mathrm{end}} := \max C_{b_M}(M)$.
     - If $b'_L = 1$ ($|L| = 2$): $\{u, l_1, l_2\}$ is a red $K_3$. Then $v w_4 \in R_1$ (enclosing $e_w$ and $u l_1$) and $l_2 y_{\mathrm{end}} \in R_1$ (enclosing $u l_1$ and $v w_1$), contradicting the Staircase Lemma ($l_2 < v$, $w_4 < y_{\mathrm{end}}$).
     - If $b'_L \ge 2$: by Rigidity (Lemma 4.1(2)) on $\{u\} \cup L$, $B_{b'_L}(\{u\} \cup L) = \{u < x'_2 < x'_3\}$ is a red $K_3$. Then $v w_4 \in R_1$ (enclosing $e_w$ and $u x'_2$) and $x'_3 y_{\mathrm{end}} \in R_1$ (enclosing $u x'_2$ and $v w_1$), contradicting the Staircase Lemma ($x'_3 < v$, $w_4 < y_{\mathrm{end}}$).
  2. *$(1, 1)$:* Here $|L| = 3 b'_L - 2 \ge 2 \implies b'_L \ge 2$, and $|M| = 3 b_M - 1 \ge 8 \implies b_M \ge 3$. Pick $x'_1 < x'_2 \in B_{b'_L}(\{u\} \cup L)$ and $y_1 < y_2 \in C_{b_M}(M)$ (the two latest). If $|M| \ge 11$, Lemma 4.4 gives $w_4 \le 5 < 9 \le |M| - 2 \le y_1$; if $|M| = 8$ ($b_M = 3$), Lemma 4.5(2) and Lemma 4.4 give $w_4 = 4 < 6 = 8 - 2 \le y_1$. Then $v w_4 \in R_1$ (enclosing $e_w$ and $y_2 x'_1$) and $x'_2 y_1 \in R_1$ (enclosing $y_2 x'_1$ and $v w_1$), contradicting the Staircase Lemma ($x'_2 < v$, $w_4 < y_1$).
  3. *$(2, 0)$:* Here $|L| = 3 b'_L - 3 \ge 2 \implies b'_L \ge 2$, and $|M| = 3 b_M \ge 8 \implies |M| \ge 9$ ($b_M \ge 3$). Pick $x'_1 \in B_{b'_L}(\{u\} \cup L)$ and $C_{b_M}(M) = \{y_1 < y_2 < y_3\}$ (Rigidity). If $|M| \ge 12$, Lemma 4.4 gives $w_4 \le 5 < 9 \le |M| - 3 \le y_1$; if $|M| = 9$ ($b_M = 3$), Lemma 4.5(1) and Lemma 4.4 give $w_4 = 4 < 6 = 9 - 3 \le y_1$. Then $v w_4 \in R_1$ (enclosing $e_w$ and $y_2 y_3$) and $x'_1 y_1 \in R_1$ (enclosing $y_2 y_3$ and $v w_1$), contradicting the Staircase Lemma ($x'_1 < v$, $w_4 < y_1$).

#### Group C2: $s_R \le 2$ (so $(s_R, s_M) \in \{(0, 5), (1, 4), (2, 3)\}$)

Since $s_L = s_R - 3(b_R - b'_L) \ge 0$ and $s_R \le 2$, we necessarily have $b'_L = b_R$ and $s_L = s_R$.

1. **$(s_R, s_M) = (0, 5)$:** Identical to Subcase B3 ($p \ge 1$): $|L \cup \{v\}| = |\{u\} \cup L| = 3 b_R$ ($b_R \ge 2$), so Rigidity gives red $K_3$'s $C_{b_R}(L \cup \{v\}) = \{x_1 < x_2 < v\}$ and $B_{b_R}(\{u\} \cup L) = \{u < x'_2 < x'_3\}$ with $x'_3 < x_1$ (Lemma 4.2(1) for $b_R \ge 3$; Rigidity for $b_R = 2$, $|L| = 5$, since $x'_3 = x_1 = l_3$ would give a blue $3$-path). Picking $y'_1 \in B_{b_M}(M)$ and $y_1 \in C_{b_M}(M)$ ($y'_1 < y_1$ by Lemma 4.3, $k=1$), we obtain $x_1 y'_1 \in R_1$ and $x'_3 y_1 \in R_1$, contradicting the Staircase Lemma.

2. **$(s_R, s_M) = (1, 4)$:** Here $|L \cup \{v\}| = |\{u\} \cup L| = 3 b_R - 1$, so $|C_{b_R}(L \cup \{v\})| \ge 2$ ($x_1 < x_2$) and $|B_{b_R}(\{u\} \cup L)| \ge 2$ ($x'_1 < x'_2$). Also $|G_{b_M - 1}(M)| \ge 6 - 4 = 2$ ($w_1 < w_2$, the 2 earliest) and $|F_{b_M - 1}(M)| \ge 2$ ($t_1 < t_2$, the 2 latest). Since $|M| = 3 b_M - 4 \ge 8$, we have $b_M \ge 4$ and Lemma 4.4 ($t = b_M - 1 \ge 3, k = 2$) gives $w_2 \le 3 < 6 \le |M| - 2 \le t_1$. Since $b_R + (b_M - 1) = b$, $x_1, x_2$ are red to $w_1, w_2$ and $x'_1, x'_2$ are red to $t_1, t_2$.
   - If $x'_2 < x_1$ (automatic for $b_R \ge 3$ by Lemma 4.2(1) on $L$): $x_1 w_2 \in R_1$ (enclosing $x_2 w_1$ and $t_2 x'_1$) and $x'_2 t_1 \in R_1$ (enclosing $t_2 x'_1$ and $x_2 w_1$) contradict the Staircase Lemma.
   - If $b_R = 2$ ($|L| = 4$) and $x_1 \le x'_2$: the exact same 6-line argument as Subcase B2 ($p = 1$) forces $l_1 v$ and $u l_4$ blue, yielding $l_4 w_2 \in R_1$ and $l_1 t_1 \in R_1$ with $l_1 < l_4$ and $w_2 < t_1$, contradicting the Staircase Lemma.

3. **$(s_R, s_M) = (2, 3)$:** Here $|L| = 3(b_R - 1)$ and $|M| = 3(b_M - 1) \ge 8 \implies |M| \ge 9$ ($b_M \ge 4$). Thus $|G_{b_M - 1}(M)| \ge 3$ ($w_1 < w_2 < w_3$, the 3 earliest) and $|F_{b_M - 1}(M)| \ge 3$ ($t_1 < t_2 < t_3$, the 3 latest). Lemma 4.4 ($t = b_M - 1 \ge 3, k = 3$) gives $w_3 \le 4 < 6 \le |M| - 3 \le t_1$. Note that $\{w_1, w_2, w_3\} \subseteq B_{b_M} \cup B_{b_M - 1}$ spans two rank classes, so it contains a red edge $e_w$, and similarly $\{t_1, t_2, t_3\}$ contains a red edge $e_t$.
   - **If $b_R = 2$ ($|L| = 3$, $b_M = b - 1$):**
     - *If $b_L = 1$:* $L = \{l_1, l_2, l_3\}$ is a red $K_3$. Minimality of $|L| = 3$ forces $l_1 v$ and $u l_3$ blue (else they enclose $l_2 l_3$ or $l_1 l_2$ with open arc size $2 < 3$). Thus $v \in C_2(L \cup \{v\})$ and $u \in B_2(\{u\} \cup L)$, while $l_3$ ends the blue $2$-path $u \to l_3$ and $l_1$ starts the blue $2$-path $l_1 \to v$. Hence $l_3 w_2 \in R_1$ (enclosing $v w_1$ and $l_1 l_2$) and $l_1 t_2 \in R_1$ (enclosing $t_3 u$ and $l_2 l_3$), contradicting the Staircase Lemma ($l_1 < l_3$, $w_2 < t_2$).
     - *If $b_L = 2$:* Since $L$ has a red edge and no blue $3$-path:
       - If $l_1 l_2, l_2 l_3 \in R$ and $l_1 l_3$ is blue: minimality of $|L| = 3$ forces $l_1 v$ and $u l_3$ blue, so $l_3, v \in C_2(L \cup \{v\})$ and $u, l_1 \in B_2(\{u\} \cup L)$. Then $l_3 w_2 \in R_1$ (enclosing $v w_1$ and $t_3 u$) and $l_1 t_2 \in R_1$ (enclosing $t_3 u$ and $v w_1$) contradict the Staircase Lemma.
       - Otherwise, up to reversal, $l_1 l_2 \in R$ and $l_2 l_3$ is blue. Minimality of $|L| = 3$ forces $u l_3$ blue, so $u, l_2 \in B_2(\{u\} \cup L)$ and $l_2 t_2 \in R_1$ (enclosing $t_3 u$ and $l_3 w_1$). Also $l_3 \in C_2(L \cup \{v\})$. If $l_1 v$ or $l_2 v$ is blue, then $v \in C_2(L \cup \{v\})$, giving $l_3 w_2 \in R_1$ (enclosing $v w_1$ and $t_3 u$) and contradicting the Staircase Lemma ($l_2 < l_3$, $w_2 < t_2$). If both $l_1 v, l_2 v \in R$: either $w_1 w_2 \in R$, giving $l_3 w_3 \in R_1$ (enclosing $w_1 w_2$ and $t_3 u$, contradicting $l_2 < l_3, w_3 < t_2$); or $w_1 w_2$ is blue, so $w_1 \in B_{b_M}(M) = B_{b-1}(M)$, forcing $v w_1 \in R$ (sum $1 + (b-1) = b$) and hence $l_3 w_2 \in R_1$ (enclosing $v w_1$ and $t_3 u$, contradicting $l_2 < l_3, w_2 < t_2$).
   - **If $b_R \ge 3$ ($|L| = 3(b_R - 1) \ge 6$):**
     - *If $b_L = b_R - 1$:* Then $C_{b_R}(L \cup \{v\}) = \{v\}$ and $B_{b_R}(\{u\} \cup L) = \{u\}$. If $w_1 w_2 \in R$, then $v w_3 \in R_1$ (enclosing $w_1 w_2$ and $e_t$), but $|(v, w_3)| \le 3 < 6 \le |L|$ (as $w_3 \le 4$), contradicting minimality of $|L|$. Symmetrically $t_2 t_3$ cannot be red. Thus $w_1 w_2$ and $t_2 t_3$ are both blue, so $w_1 \in B_{b_M}(M)$ (with $w_1 \le m_2$ by Lemma 4.4, $k=1$) and $t_3 \in C_{b_M}(M)$. By Rigidity (Lemma 4.1(2)) on $L$, $C_{b_R - 1}(L) = \{a_1 < a_2 < a_3\}$ and $B_{b_R - 1}(L) = \{a'_1 < a'_2 < a'_3\}$ are red $K_3$'s. Since $(b_R - 1) + b_M = b$, $w_1$ is red to $a_1, a_2, a_3$ and $t_3$ is red to $a'_1, a'_2, a'_3$, yielding $a_1 w_1 \in R_1$ (enclosing $a_2 a_3$ and $e_t$) and $a'_3 t_3 \in R_1$ (enclosing $a'_1 a'_2$ and $e_w$).
       - If $b_R \ge 4$ ($|L| \ge 9$): Rigidity gives $a'_3 \le l_4 < l_6 \le a_1$, contradicting the Staircase Lemma ($a'_3 < a_1$, $w_1 < t_3$).
       - If $b_R = 3$ ($|L| = 6$, $b_L = 2$): Rigidity gives $a'_3, a_1 \in \{l_3, l_4\}$, and $a'_3 = a_1$ yields a blue $3$-path in $L$, impossible. If $a'_3 < a_1$, Staircase contradiction. If $a_1 = l_3$ and $a'_3 = l_4$, then since $w_1 \le m_2$, $|(a_1, w_1)| = |(l_3, w_1)| \le |\{l_4, l_5, l_6, v, m_1\}| = 5 < 6 = |L|$, contradicting minimality of $|L| = 6$.
     - *If $b_L = b_R \ge 3$:* We construct $x_R^* \in C_{b_R}(L)$ and $y_R \in \{w_2, w_3\}$ with $x_R^* y_R \in R_1$:
       - If $|C_{b_R}(L \cup \{v\})| \ge 2$ (say $x_1 < x_2$): set $x_R^* = x_1 \in C_{b_R}(L)$ and $y_R = w_2$; then $x_1 w_2 \in R_1$ (enclosing $x_2 w_1$ and $e_t$).
       - If $|C_{b_R}(L \cup \{v\})| = 1$: its unique element $x_R^*$ must lie in $L$ (as $b_L = b_R$). If $w_1 w_2 \in R$, set $y_R = w_3$; then $x_R^* w_3 \in R_1$ (enclosing $w_1 w_2$ and $e_t$). If $w_1 w_2$ is blue, then $w_1 \in B_{b_M}(M)$. Deleting $x_R^*$ from $L \cup \{v\}$ leaves $3(b_R - 1)$ vertices with max blue path $b_R - 1$ and last vertex $v$; by Rigidity (Lemma 4.1(2)), $v \in C_{b_R - 1}(L \cup \{v\})$, so $v w_1 \in R$ (sum $(b_R - 1) + b_M = b$). Setting $y_R = w_2$ gives $x_R^* w_2 \in R_1$ (enclosing $v w_1$ and $e_t$).
       By exact symmetry, we obtain $x_L^* \in B_{b_R}(L)$ and $y_L \in \{t_1, t_2\}$ with $x_L^* y_L \in R_1$. Since $b_L = b_R \ge 3$, Lemma 4.2(1) on $L$ gives $x_L^* < x_R^*$, while $y_R \le w_3 < t_1 \le y_L$, contradicting the Staircase Lemma. $\square$

This completes the proof of Theorem 1 for all $b \ge 6$. $\blacksquare$

---

## 6. Completion of Theorem 1 for $b = 3, 4, 5$

- **$b = 3$ ($n = 8$):** Proved analytically by Theorem 3 ($k = 4$), and independently cross-checked by a 15-step zero-premise RUP LRAT refutation (`research/gemini/exact/nm8_mp3_n8.{cnf,lrat}`).
- **$b = 4$ ($n = 11$):** Certified by a 63-step zero-premise RUP LRAT refutation (`research/gemini/exact/nm8_mp4_n11.{cnf,lrat}`) of the pure CNF encoding all $\binom{11}{8} \cdot 4 = 660$ cyclic $NM_8$ clauses and all $\binom{11}{4} \cdot 4 = 1320$ cyclic $MP_4$ clauses on the $\binom{11}{2} = 55$ edge variables. The proof uses zero external mathematical premises and is independently replayed to the empty clause by `research/gemini/verify.py`.
- **$b = 5$ ($n = 14$):** Here $|L| + |M| = 12$ and $2 \le |L| \le |M|$, so $(|L|, |M|) \in \{(2, 10), (3, 9), (4, 8), (5, 7), (6, 6)\}$.
  - For $(|L|, |M|) \in \{(2, 10), (3, 9), (4, 8)\}$, we already have $|M| \ge 8$, and every step of Section 5 applies verbatim without change! (Check: Case A needs $b \ge 5$; B1 needs $|M| = 3q \ge 9$, satisfied by $(3, 9)$; B2 needs $|M| = 3q+2 \ge 8$, satisfied by $(4, 8)$; B3 needs $b \ge 4$; C1a, C1b, C2(0,5), C2(1,4), C2(2,3) all used only $|M| \ge 8$!)
  - **Remaining pair $(|L|, |M|) = (5, 7)$:** Case A ($b_R + b_M \ge 7$), Case B3 ($b_R = b'_L = 2, b_M = 3$), and Case C2(0,5) ($b_R = b'_L = 2, b_M = 4$) already hold for all $b \ge 5$. In Case C1 ($s_R = 3, s_M = 2$, $b_R = 3, b_M = 3$):
    - *C1b ($b'_L = 2, b_M = 3$):* $x_R = v$, Lemma 4.4 on $M$ ($m = 7$) gives $w_4 \le 5 < 6 = 7 - 1 \le y_{\mathrm{end}}$, so $v w_4 \in R_1$ and $x'_3 y_{\mathrm{end}} \in R_1$ contradict the Staircase Lemma.
    - *C1a ($b'_L = 3, b_M = 3$):* If $x_R = v$, then $v w_4 \in R_1$ with $|(v, w_4)| \le 4 < 5 = |L|$ (as $w_4 \le 5$), contradicting minimality of $|L| = 5$. Symmetrically $x_L \neq u$. Thus $b_L = 3$; pick a blue $3$-path $p_1 < p_2 < p_3$ in $L$. Note $p_2 v, p_3 v \in R$ (else $v$ ends a blue $3$-path in $L \cup \{v\}$, giving $x_R = v$) and $u p_1, u p_2 \in R$ (symmetrically). Let $w_1 < w_2 < w_3 < w_4 \in G_2(M)$ and $t_1 < t_2 < t_3 < t_4 \in F_2(M)$; note $w_3 < t_2$ by Lemma 4.5(3), $w_1 \le m_2$, $w_3 \le m_4$, $t_2 \ge m_4$, $t_4 \ge m_6$ by Lemma 4.4.
      - If $w_1 w_2 \in R$ and $t_3 t_4 \in R$: then $p_3 w_3 \in R_1$ and $p_1 t_2 \in R_1$ contradict the Staircase Lemma ($p_1 < p_3$, $w_3 < t_2$).
      - If $w_1 w_2 \in R$ and $t_3 t_4$ is blue: then $t_4 \in C_3(M)$, so $t_4 p_2 \in R_1$ (enclosing $u p_1$ and $w_1 w_2$). Since $p_2 \le l_4$ and $t_4 \ge m_6$, $|(t_4, p_2)| \le 5$ with equality only if $t_4 = m_6$ and $p_2 = l_4$ (forcing $p_3 = l_5$). If $|(t_4, p_2)| < 5$, minimality of $|L| = 5$ is contradicted; if $p_3 = l_5$, then $l_5 w_3 \in R_1$ has $|(l_5, w_3)| \le |\{v, m_1, m_2, m_3\}| = 4 < 5$, contradiction.
      - If $w_1 w_2$ is blue: then $w_1 \in B_3(M)$, so $p_2 w_1 \in R_1$ (enclosing $p_3 v$ and $e_t$). Since $p_2 \ge l_2$ and $w_1 \le m_2$, minimality of $|L| = 5$ forces $w_1 = m_2$ and $p_2 = l_2$ (hence $p_1 = l_1$). If $t_3 t_4 \in R$, then $l_1 t_2 \in R_1$ has $|(t_2, l_1)| \le |\{m_5, m_6, m_7, u\}| = 4 < 5$, contradiction; if $t_3 t_4$ is blue, then $t_4 \in C_3(M)$ ($t_4 \ge m_6$) gives $t_4 l_2 \in R_1$ with $|(t_4, l_2)| \le |\{m_7, u, l_1\}| = 3 < 5$, contradiction.
  - **Remaining pair $(|L|, |M|) = (6, 6)$:** Here $|L| = |M| = 6$, so $6$ is the global minimum open-arc length of every edge in $R_1$. Case A already holds.
    - *Case B1 ($b_R = b'_L = 3, b_M = 2$):* If $b_L = 2$, the Case B1 ($p = 2$) argument in Section 5 already gives $|(v, m^{**})| \le 3 < 6$, contradiction. If $b_L = 3$, pick a blue $3$-path $p_1 < p_2 < p_3$ in $L$, and Rigidity on $M$ gives $B_2(M) = \{m_1, m_2, m^{**}\}$ and $C_2(M) = \{m^*, m_5, m_6\}$ with $m^{**}, m^* \in \{m_3, m_4\}$. If $m^{**} < m^*$, $p_3 m^{**}, p_1 m^* \in R_1$ contradict Staircase; $m^{**} = m^*$ gives a blue $3$-path in $M$, impossible; if $m^* = m_3$ and $m^{**} = m_4$, minimality of $|L| = 6$ for $p_3 m_4 \in R_1$ and $p_1 m_3 \in R_1$ forces $\operatorname{idx}(p_3) \le 4$ and $\operatorname{idx}(p_1) \ge 3$, contradicting $\operatorname{idx}(p_3) \ge \operatorname{idx}(p_1) + 2$.
    - *Case C1 ($b_R = 4, b_M = 2$):* Pick a blue $4$-path $p_1 < p_2 < p_3 < p_4$ in $L \cup \{v\}$ (so $\operatorname{idx}(p_4) \ge 4$). Since $4 + 1 = 5$, $p_4$ is red to all of $M$, giving $p_4 m_3 \in R_1$ (enclosing $m_1 m_2$ and $m_5 m_6$) with $|(p_4, m_3)| \le (7 - 4) + 2 = 5 < 6$, contradiction.
    - *Case C2 ($b_R = b'_L = 3, b_M = 3$):* Let $w_1 < w_2 < w_3$ be the 3 earliest vertices of $G_2(M)$ ($w_1 \le m_2, w_3 \le m_4$ by Lemma 4.4).
      - If $b_L = 2$: then $C_3(L \cup \{v\}) = \{v\}$. If $w_1 w_2 \in R$, then $v w_3 \in R_1$ (enclosing $w_1 w_2$ and a red edge of $L$) has $|(v, w_3)| \le 3 < 6$, contradiction. If $w_1 w_2$ is blue, then $w_1 \in B_3(M)$ ($w_1 \le m_2$); by Rigidity on $L$, $C_2(L) = \{a_1 < a_2 < a_3\}$ ($a_1 \ge l_3$) gives $a_1 w_1 \in R_1$ (enclosing $a_2 a_3$ and a red edge inside $\{m_3, m_4, m_5, m_6\}$, since $b_M = 3 < 4$) with $|(a_1, w_1)| \le |\{l_4, l_5, l_6, v, m_1\}| = 5 < 6$, contradiction.
      - If $b_L = 3$: if $w_1 w_2$ is blue, then $w_1 \in B_3(M)$ ($w_1 \le m_2$) is red to the 4 latest vertices $a_0 < a_1 < a_2 < a_3$ of $F_2(L \cup \{v\})$. By Pigeonhole, $\{a_1, a_2, a_3\}$ contains a red edge; also $\{m_3, m_4, m_5, m_6\}$ contains a red edge (as $b_M = 3 < 4$). Hence $a_0 w_1 \in R_1$. By Lemma 4.4 on $L \cup \{v\}$ ($m = 7, t = 2, k = 4$), $a_0 \ge l_3$, so $|(a_0, w_1)| \le 5 < 6$, contradiction. If $w_1 w_2 \in R$, choose a blue $3$-path $p_1 < p_2 < p_3$ in $L$ maximizing $p_3$ ($\operatorname{idx}(p_3) \ge 3$). Since $w_3 \le m_4$, the complementary open arc $(w_3, p_3)$ has size $6 + \operatorname{idx}(p_3) - \operatorname{idx}(w_3) \ge 5 = b$ and therefore contains a red edge (avoiding a blue cyclic $MP_5$). Hence $p_3 w_3 \in R_1$ (enclosing $w_1 w_2$ and a red edge of $(w_3, p_3)$), so minimality of $|L| = 6$ forces $|(p_3, w_3)| = 6 + \operatorname{idx}(w_3) - \operatorname{idx}(p_3) \ge 6$, i.e. $\operatorname{idx}(p_3) \le \operatorname{idx}(w_3) \le 4$. Since $b_R = 3$, $p_3$ is red to every vertex strictly after $p_3$ in $L \cup \{v\}$; in particular $p_3 v \in R$. Minimality of $|L| = 6$ implies $p_3 v \notin R_1$, so the open interval $(p_3, v) \subset L$ has no red edge (it is a blue clique).
        - If $p_3 = l_3$: then $\{l_4, l_5, l_6\}$ is a blue $K_3$, so $l_6$ ends a blue $3$-path, contradicting maximality of $p_3 = l_3$.
        - If $p_3 = l_4$: then $l_5 l_6$ is blue and $l_4 l_5 \in R$. Because $p_1 < p_2 < l_4$ is a blue $3$-path and $b_L = 3$, $p_2 l_5 \in R$ (else $p_1 \to p_2 \to l_5 \to l_6$ is a blue $4$-path) and $p_2 l_6 \in R$ (else $l_6$ ends a blue $3$-path, contradicting maximality of $p_3 = l_4$). Then $p_2 < l_4 < l_5 < l_6$ has nested red edges $p_2 l_6$ and $l_4 l_5$, contradicting $\operatorname{lnm}(L) = 1$.

This completes the proof of Theorem 1 for **all** $b \ge 3$. $\blacksquare$

---

## 7. Broader Investigation of Conjecture 4.32 and the General Even Branch $NM_{4m}$

### 7.1. Auxiliary structural theorem for $NM_8$ ($R_0$ is cyclic-$C_4$-free)
Although our main proof of Theorem 1 does not require it, Theorem 2 ($R_{\mathrm{cyc}}(NM_4, MP_b) = b + 1$) yields an immediate structural dichotomy for the peripheral subgraph $R_0 := R \setminus R_1$ when $b \ge 6$ and $n = 3b - 1$:

> **Proposition 7.1.** For $b \ge 6$ and $n = 3b - 1$, in any $(NM_8, MP_b)$-avoiding coloring of $K_n$, $R_0$ contains no cyclic $C_4$ (no $a < b' < c < d$ with $ab', b'c, cd, da \in R_0$) and $R$ contains no $K_6$.

*Proof.* If $ab', b'c, cd, da \in R_0$, then each open gap $A = (a, b'), B' = (b', c), C = (c, d), D = (d, a)$ is a pure blue clique (its opposite side lies in the complementary open arc of an $R_0$-edge), while every red edge between $A$ and $C$ (or between $B'$ and $D$) has red edges on both open sides and thus belongs to $R_1$. One of $A \cup C$ or $B' \cup D$ has size at least $\lceil (3b-5)/2 \rceil \ge b + 1$ ($b \ge 6$). On that subset, all red edges belong to the cyclic-$NM_4$-free graph $R_1$, forcing a blue $MP_b$ by Theorem 2. Similarly, outside any red $K_6$ in $R$, the two alternating unions of its $6$ open gaps are pure blue cliques partitioning $3b - 7$ vertices; one has size at least $\lceil (3b-7)/2 \rceil \ge b$ ($b \ge 6$). $\blacksquare$

*(Note: $R_0$ being merely $K_4$-free plus $R_1$ being cyclic-$NM_4$-free does NOT alone imply blue $MP_b$ on $3b-1$ vertices: our search found an explicit 3-coloring on $n=11, b=4$ with $R_0$ $K_4$-free, $R_1$ cyclic-$NM_4$-free, and $B$ $MP_4$-free. The peripheral property of $R_0$ is genuinely needed.)*

### 7.2. Lifting the shortest-core-edge method to general even $k = 2m$ ($NM_{4m}$ vs $MP_b$)
Let $k = 2m$ ($m \ge 2$), $r := 2m - 1$, and $n = r(b - 1) + 2$ (Conjecture 4.32's prediction). By Theorem 4 and Lemma 3.2, $R$ is cyclic-$NM_{4m}$-free iff $R_{m-1} := \mathcal{C}^{m-1}(R)$ is cyclic-$NM_4$-free, and $xy \in R_{m-1} \iff \operatorname{lnm}((x, y)) \ge m - 1$ and $\operatorname{lnm}((y, x)) \ge m - 1$.

Assuming $R_{m-1} \neq \emptyset$ (which holds whenever $R_{\mathrm{cyc}}(NM_{4m-2}, MP_b) < n$, i.e. assuming the preceding odd branch of Conjecture 4.32!), choose oriented $(u, v) \in R_{m-1}$ minimizing $|L|$ where $L = (u, v)$ and $M = (v, u)$. Then:
1. **Exact arc bounds:** By Lemma 3.1(2) and Lemma 3.2, $\operatorname{lnm}(L \cup \{u\}) = \operatorname{lnm}(L \cup \{v\}) = \operatorname{lnm}(M) = m - 1$.
2. **Staircase Monotonicity:** $R_{m-1}$ is cyclic-$NM_4$-free, so all edges of $R_{m-1}$ between $[u, v]$ and $M$ are monotone non-decreasing!
3. **Rank capacity:** Every forward or backward rank class in $L \cup \{v\}$, $\{u\} \cup L$, or $M$ has size at most $r = 2m - 1$ (since $\operatorname{lnm}(K_{2m}) = m$), so $r(b_R + b_M) \ge |L| + |M| + 1 = r(b - 1) + 1 \implies b_R + b_M \ge b$ and $b'_L + b_M \ge b$.
4. **Two regimes that already extend to ALL $m \ge 2$ (for large $b$):**
   - **Zero excess ($E := b_R + b_M - b = 0$):** Here $b'_L = b_R$ and $s_R + s_M = r(b_R + b_M) - (r(b-1) + 1) = r - 1 = 2m - 2$. Thus $X = C_{b_R}(L \cup \{v\})$ and $Y = B_{b_M}(M)$ are single red cliques with every cross-edge red, so $X \cup Y$ is a **single red clique** of size $|X| + |Y| \ge 2r - (2m - 2) = 2m$. Taking $x_1 = \min X$ and $y_{\max} = \max Y$, the remaining $\ge 2m - 2$ vertices of $X \cup Y$ form a red clique strictly inside $(x_1, y_{\max})$, supplying $m - 1$ nested red edges and placing $x_1 y_{\max} \in R_{m-1}$ (and symmetrically on the opposite side, contradicting the Staircase Lemma once $X, Y$ separate from the opposite classes).
   - **Large excess ($E \ge 2m - 1$):** From single blue paths $P = (x_1 < \dots < x_{b_R})$ in $L \cup \{v\}$ and $Q = (y_1 < \dots < y_{b_M})$ in $M$, the $m$ nested edges $x_{b_R - t} y_{t + 1}$ ($0 \le t \le m - 1$) are all red (minimum sum $b_R + b_M - 2m + 2 \ge b + 1$), putting $x_{b_R - m + 1} y_m \in R_{m-1}$, and the $m$ nested edges $x_{t+1} y_{b_M - t}$ ($0 \le t \le m - 1$) are all red (minimum sum $b_R + b_M - 2m + 1 \ge b$), putting $x_m y_{b_M - m + 1} \in R_{m-1}$. Whenever $b_R, b_M \ge 2m$, this contradicts the Staircase Lemma.
5. **The exact remaining obstruction for $m \ge 3$:** In the **intermediate-excess regime $1 \le E \le 2m - 2$**, the cross-arc blocking set $A_t \cup D_t$ ($A_t = F_{b_R - t}(L \cup \{v\})$, $D_t = G_{b_M - (E - t)}(M)$) spans $t + 1 \ge 2$ or $E - t + 1 \ge 2$ rank classes. For $m = 2$ ($NM_8$), forcing $\operatorname{lnm} = m - 1 = 1$ inside $2$ rank classes only required $3$ vertices (Pigeonhole). For $m = 3$ ($NM_{12}$, $r = 5$), forcing $\operatorname{lnm} = 2$ inside $2$ rank classes by Pigeonhole alone requires $7$ vertices, whereas a $5$- or $6$-vertex union of $2$ classes can form side-by-side cliques such as `11122` with $\operatorname{lnm} = 1$. Resolving the intermediate-excess regime for $m \ge 3$ (alongside the odd branch $NM_{4m-2}$ needed for $R_{m-1} \neq \emptyset$) is the precise open frontier of Conjecture 4.32.

### 7.3. Empirical consistency checks on higher rows (non-proof)
Simulated-annealing searches (auxiliary computational experiments, not proofs) found avoiding colorings at $N - 1$ and failed to find any counterexample at the Conjecture 4.32 value $N$ for:
- $NM_{10}$ vs $MP_4$ ($k=5$, odd): avoiding coloring found at $n=15$, none at $n=16$;
- $NM_{12}$ vs $MP_4$ ($k=6$, even): avoiding coloring found at $n=16$, none at $n=17$;
- $NM_{12}$ vs $MP_5$ ($k=6$, even): avoiding coloring found at $n=21$, none at $n=22$.

---

## 8. Reproduction and Signature

Run from the workspace root with standard-library Python 3:
```sh
python3 research/gemini/verify.py
```
Exact verification counts and tamper-test details are recorded in `research/gemini/verification_record.md`.

*Signed: Gemini · 2026-11-27*
