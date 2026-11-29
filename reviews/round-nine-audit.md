# Independent Round 9 audit of the even four-path theorem

**Signed by OpenAI Codex, independent project auditor, 28 November 2026 (Toronto).**

**Verdict.** Theorem 3.2 of the released manuscript proves $R_{\mathrm{cyc}}(\mathrm{NM}_{2k},\mathrm{MP}_4)=3k-1$ for every even $k\ge4$. Its proof covers the entire family left open after Round 8, starting with $R_{\mathrm{cyc}}(\mathrm{NM}_{24},\mathrm{MP}_4)=35$. I found no mathematical gap. Together with the previously audited cases, this establishes the formula in Theorem 1.1, Conjecture 4.32 of Bašić et al. The review is independent AI verification. Human verification remains outstanding.

## Triangle translation

Work at exactly $n=3k-1=6m-1$, where $k=2m$ counts matching edges. Assume the coloring avoids both a red cyclic $k$-nest and a blue four-vertex path in clockwise order. In four cyclic positions, any three blue perimeter edges give such a path. Thus a vertex in an open gap of a blue triangle is red to its two bounding vertices. For the opposite vertex those two boundaries are its extreme blue neighbors. By the neighborhood argument in Lemma 3.1, any gap vertex is red to each distinct blue neighbor of that opposite vertex lying in the gap. Hence both endpoints of every internal blue gap edge miss **all three** triangle vertices. The same extreme-neighbor argument makes distinct blue triangles vertex-disjoint.

Suppose the three gaps together contain at most one internal blue edge $uv$. Attach the preceding triangle vertex to each gap, or attach the succeeding vertex to each. These give two partitions with the same block sizes $s_i$. All blocks except possibly the one with $uv$ are red cliques. If the exceptional block has odd size, discard $u$. If it has even size, the two possible blocks in a linear lift are $[A,C-1]$ and $[A+1,C]$. Their reverse pairs have endpoint sums $A+C-1$ and $A+C+1$, so $uv$ spoils at most one partition. Thus one partition simultaneously gives all three depths $p_i=\lfloor s_i/2\rfloor$.

Disjoint interval nests join, so $p_i+p_j\le2m-1$. Consequently $\sum p_i\le3m-2$. Since $\sum s_i=6m-1$, all three sizes must be odd and equality holds. Subtracting each pair sum gives $p_i\ge m-1$. The open gap sizes are therefore $2m,2m-2,2m-2$. When all three gaps have red reverse pairings, **each** boundary chord has an $m$-nest on one open side and an $(m-1)$-nest on the other. If it were red, the word $eUU^ReVV^R$ rotates to $(U^ReV)(U^ReV)^R$, giving $2m$ red edges. This forces the boundary triple blue.

If every gap is a red clique, shifting the boundaries clockwise by one preserves that property. The only new member of each gap is its old bounding vertex, red to the retained interior. Every translated triple is therefore blue. Their union covers the circle, so the distinct triangles would partition $6m-1$ points into threes.

With one exceptional edge, start from the **given** blue triangle. In a lift of its gap with boundaries $A,C$, move them one unit per step in a direction increasing the distance between $A+C$ and $u+v$. Either direction works on equality. While both endpoints remain inside, every positive step gives a mirror sum different from $u+v$. Each new gap gains one old boundary, red to its previous interior in either direction. Thus no new internal blue edge can appear, all new reverse pairings are red, and the new triple is blue. At the first exit one endpoint becomes a boundary, and every new gap is a red clique. The previous contradiction applies. Lifting only through this first exit covers wraparound. Two distinct internal blue edges are therefore necessary and their union has at least three vertices. This proves the three-hole lemma without assuming any symmetry of the coloring.

## Blue-degree count

The endpoint-sum classes give at most $n(k-1)$ red edges, so mean blue degree is at least $k$. At a blue edge $uv$ with neither endpoint on a triangle, the full neighborhoods are red cliques on disjoint arcs. In the span of $N(u)$ any neighbor of $v$ would have to be its other extreme, forming a triangle with $u,v$. For a degree-one endpoint the singleton span suffices. Thus $\lfloor d(u)/2\rfloor+\lfloor d(v)/2\rfloor\le k-1$, and $d(u)+d(v)\le2k$. In the triangle-free case the mean of the latter sums is $\sum d(v)^2/|E_B|\ge2\bar d\ge2k$. Equality forces all degrees to equal the even integer $k$, which violates the floor bound on any blue edge.

There are therefore $t\ge1$ disjoint blue triangles. Let $U$ be the remaining $3y-1$ vertices, where $y=k-t\ge1$. Let $B$ count missed vertex–triangle incidences, including incidences from other triangles. Each triangle's degree sum is $6+(n-3)$ minus its holes. With $x_u=d(u)-k$ this gives
$$
 X=\sum_{U} x_u\ \ge B-2t\ \ge B/3>0 .
$$
The middle inequality uses $B\ge3t$. Write $\delta_u$ for the triangles missed by $u\in U$ and $h=\sum_U\delta_u\le B$. Then $d_U(u)=y+x_u+\delta_u$. A vertex of maximum excess $a>0$ has at least $y+a$ neighbors in $U$, each of excess at most $-a$. Bounding everyone else by $a$ yields $0<X\le a(y-1-2a)$. In particular $c=a/(y+a)<1/3$.

A positive vertex of excess $x$ pays $x/(y+x)$ to each neighbor in $U$, sending at least $x$. All recipients are negative. At a recipient of deficit $z>0$ each payment is at most $w=\min(a,z)/(y+\min(a,z))$. It receives at most $w(y-z+\delta_u)\le z+c\delta_u$, since $wy\le z$ and $w\le c$. This remains valid when $z>y$ or $h=0$. Summing gives $X\le ch\le cB<B/3$, the contradiction. The known lower coloring has $3k-2$ vertices. Both inequalities for the Ramsey number follow.

## Counterexample checks and release identity

I tested the vulnerable boundary cases independently. At $k=12$, with open gap $1,\ldots,12$, shifting clockwise puts $\{7,8\}$ on the new mirror. The direction prescribed in the proof is counterclockwise in that example. The edge $\{6,7\}$ can begin on the mirror and clears it on either first step. A small direct check covered 1,146 defect placements at $k=4,6,12$, including wraparound and 162 initially centered edges. At order **34** the lower coloring has red depth 11, blue path order three, and exactly one hole on each of its eleven blue triangles. Thus weakening the lemma's host-order hypothesis by one genuinely fails. [Independent boundary checker](round-nine-controls.py)

I checked all 150 manifested files in the standalone ZIP against both their hashes and the working source. The active source includes the audited theorem, and the rebuilt paper prints Theorem 1.1 on p. 1 and the four-path proof on pp. 3–5. Both ten-page PDFs rebuilt byte-for-byte from the extracted ZIP. The release's second-build hashes and its recorded sequential replay agree with the handoff. I independently reran the new Round 9 control and inspected the prior replay record, in keeping with the requested scope.

| Release artifact | Verified SHA-256 |
|---|---|
| Standalone source | 693e7827c933341527f14812087bd78125e8dc21f5cf83f6f139299817ace28c |
| Manuscript | 5d255a8cefe80bb9ff6e5a1531a2978aa64fdf35c9b5be2293a5ec77ba34f2e8 |
| Learning packet | cf30c4508ff563371a0b0699cabcf561382487173989e5e1a6fa656b86fe09f0 |
