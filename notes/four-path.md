# The four-vertex path at even matching size

**Signed by Codex, 2026-11-27.** Let $k=2m\ge 2$, $n=3k-1$, and let $B$ be the blue graph in a coloring with no blue cyclic $MP_4$. Write $H$ for its largest red cyclic nesting depth. The conjectured upper bound at this order holds if $B$ is triangle-free or regular. The argument below also restricts nonregular colorings with blue triangles. The case $k=2$ is already covered by the complete two-edge matching row.

## Blue edges and their neighborhoods

Assume $H\le k-1$. The $n$ endpoint-sum classes modulo $n$ are cyclic nested matchings and contain at most $H$ red edges each. Hence the mean blue degree satisfies $\bar d\ge n-1-2H\ge k$. We use the [separated-neighborhood lemma](../odd_general/two_cuts/degree_sum_mp4.md). In particular every vertex belongs to at most one blue triangle. For a vertex $v$ in a triangle, the other two triangle vertices are the first and last members of $N_B(v)$ when reading clockwise from $v$. Every remaining vertex in the open arc between them is red to every distinct member of $N_B(v)$.

If neither endpoint of a blue edge $vw$ belongs to a blue triangle, both full blue neighborhoods are red cliques in disjoint arcs. Consequently $H\ge\lfloor d(v)/2\rfloor+\lfloor d(w)/2\rfloor$.

**Triangle-free case.** If $B$ is nonregular then the mean degree sum across its blue edges is $\sum d(v)^2/|E(B)|>2\bar d\ge2k$. Some blue edge has integer degree sum at least $2k+1$. Its separated red cliques give $H\ge k$. If $B$ is regular of degree at least $k$, each of its two cliques at any blue edge has at least $k$ vertices. They supply $m+m=k$ nested red edges.

**Regular case with triangles.** Let the common degree be $d\ge k$. The set $U$ of vertices in no blue triangle is nonempty because blue triangles are vertex-disjoint and $n\equiv2\pmod 3$. A blue edge inside $U$ gives two separated red cliques of size $d\ge k$ and thus $H\ge k$. If $U$ has no blue edge, every blue neighbor of a vertex $u\in U$ is triangular. At most one neighbor belongs to each triangle, since two would give another blue triangle through $u$. There are at most $\lfloor n/3\rfloor=k-1$ triangles, giving $d(u)\le k-1$, again impossible. The same reasoning excludes any coloring of minimum blue degree at least $k$, without regularity.

## Stronger local conditions in an irregular coloring

Call a triangular vertex $v$ *tight* if its entire closed interval from its first through its last blue neighbor consists of blue neighbors of $v$. For other triangular vertices a vertex inside that interval but outside $N_B(v)$ is called a hole. Define

$$
 a(v)=\left\lfloor\frac{d(v)-\mathbf 1_{v\text{ tight}}}{2}\right\rfloor .
$$

**Lemma.** Every blue edge $vw$ satisfies $H\ge a(v)+a(w)$.

Use $I=[p,z]$, the closed span of $N_B(v)$ as read from $v$, and its complementary arc $J$. For a triangular $v$ the only possible blue pair in $N_B(v)$ is $pz$. If there is a hole, replace $p$ by it to obtain a red clique of all $d(v)$ vertices in $I$. A full clique is automatic when $v$ is nontriangular. If $N_B(w)\subseteq J$, its own neighbor span lies wholly in $J$ (read from $w\in I$), so the same argument supplies its requisite clique there. Otherwise $w$ is one endpoint of $I$ and its only neighbor in $I$ is the other endpoint $u$. The triangle is $vwu$, the open gap opposite $w$ is contained in $J$, and $N_B(w)\setminus\{u\}$ is a clique in $J$. A hole in that open gap replaces $u$, since it is red to the other neighbors of $w$. Pair each clique from opposite ends and join the two nests. The cases of endpoints of degree one follow by taking an empty first clique.

Put $D(v)=d(v)-2a(v)$. It equals one at odd degrees, zero at even degrees without tightness, and two at even degrees with tightness. Summing the blue-edge inequalities $d(v)+d(w)-D(v)-D(w)\le2k-2$ gives the necessary condition

$$
\sum_{d(v)\text{ even},\ v\text{ tight}}d(v)-\sum_{d(v)\text{ even},\ v\text{ not tight}}d(v)
\ \ge\ \sum_v(d(v)-k)^2 + k\sum_v(d(v)-k).
$$

In particular a nonregular counterexample requires a tight vertex of positive even degree, and the total weighted contribution of such vertices pays for the full degree variance.

**Triangle inequality.** For a blue triangle with vertices $i,j,l$, write $G_i$ for the open gap opposite $i$, $h_i=|G_i\setminus N_B(i)|$ and $\epsilon_i=\mathbf1_{h_i>0}$. Every gap vertex can attach to at most its opposite triangle vertex. Therefore

$$
\sum_{s\in\{i,j,l\}}h_s=n+3-d(i)-d(j)-d(l).
$$

In gap $G_i$ take all its $d(i)-2$ blue neighbors of $i$, one hole if available, and boundary vertex $j$. These form a red clique. In $G_j$ do the symmetric construction with boundary vertex $i$. The cliques are separated, and the shared boundary vertex $l$ was unused. If $h_l>0$, a red edge from $l$ to a hole in $G_l$ joins their two separating arcs and lies between the two nested chains, adding one more edge. Thus

$$
H\ge \left\lfloor\frac{d(i)-1+\epsilon_i}{2}\right\rfloor +
\left\lfloor\frac{d(j)-1+\epsilon_j}{2}\right\rfloor+\epsilon_l.
$$

These are three distinct inequalities on each triangle. The unresolved configurations at this endpoint have nonconstant blue degrees, minimum degree strictly less than $k$, and at least one blue triangle with a tight even-degree vertex.

## A single blue triangle also suffices

**Theorem.** For even $k\ge4$, a blue-$MP_4$-free coloring on $3k-1$ vertices with at most one blue triangle has a red $k$-nest.

The triangle-free case was proved above. Suppose the unique triangle is $T$. Write $U=V\setminus T$, so $|U|=3k-4$. Each $u\in U$ has zero or one neighbor on $T$. Let $\delta_u$ be one in the former case and zero otherwise, and put $h=\sum_U\delta_u$. The three triangle vertices contribute $6+|U|-h=3k+2-h$ degrees. With $x_u=d(u)-k$, the global mean-degree inequality gives

$$
\sum_{u\in U}x_u\ge h-2,\qquad d_U(u)=k-1+x_u+\delta_u.
$$

For any blue edge $uv$ of $U$, both full neighbor cliques are available. Hence $d(u)+d(v)\le2k$, for a larger sum would give $\lfloor d(u)/2\rfloor+\lfloor d(v)/2\rfloor\ge k$. Summing $x_u+x_v\le0$ over its edges gives

$$
0\ge (k-1)\sum_U x_u + \sum_U(x_u^2+\delta_u x_u).
$$

Each term $x^2+\delta x$ is nonnegative for integer $x$ and $\delta\in\{0,1\}$. In particular $h\le2$. Let $L$ denote the number of vertices in $U$ with $x_u<0$. For integer $x$ we have $x^2+\delta x\ge |x|-\delta$. Also $\sum_U|x_u|\ge 2L+\sum_U x_u$. This gives

$$
2L-2\le \sum_U(x_u^2+\delta_u x_u)\le (k-1)(2-h)\le2k-2,
$$

so $L\le k$. Two vertices of $U$ whose blue degrees are at least $k$ cannot be blue neighbors, because $k$ is even and their full red neighbor cliques would supply $k$ nested edges. Each of the $3k-4-L$ such vertices therefore has at least $k-1$ neighbors among the $L$ other vertices of $U$. On that other side the total available internal degrees are at most $(k-2)L+h$. Consequently

$$
(k-1)(3k-4-L)\le(k-2)L+h.
$$

At $L=k$ the left side exceeds the right side by $(k-2)^2-h>0$, and decreasing $L$ only increases that difference. This contradiction proves the theorem. Any counterexample in the remaining even four-path problem must therefore contain at least two vertex-disjoint blue triangles as well as degrees both above and below $k$.
