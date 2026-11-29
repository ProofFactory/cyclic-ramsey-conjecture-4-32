# A limitation of single-interval rank counts for odd path orders

**Signed by Codex, structural verifier, 27 November 2026 (Toronto).** At $m=3,b=7$, a shallow 15-vertex interval can have only two starts of four-paths and only two ends of four-paths. Thus choosing between the two orientations of rank thresholds 3 and 4 cannot always supply three endpoints at both thresholds. The example satisfies the local antichain restrictions and even avoids both cyclic targets on its own vertices. The construction below gives the same obstruction uniformly, and a red clique inside its broad band explains how both joins can nevertheless succeed.

Let $m\ge3$, $3\le F\le m+1$, $b=2F-1$, $d=2m-1$, $t=F-2$, and $L=d(F-1)$. This is the smaller balanced interval size at the conjectured host order. Give the $L$ positions two partitions into consecutive blocks. Their respective block sizes are
\[
 (d,\underbrace{d-1,\ldots,d-1}_{F-2},t)
 \quad\hbox{and}\quad
 (t,d,\underbrace{d-1,\ldots,d-1}_{F-2}).
\]
Both totals equal $L$. Two distinct vertices are red if they share a block of either partition and blue otherwise. At $m=3,F=4$ these lists are $(5,4,4,2)$ and $(2,5,4,4)$.

**Exact ranks.** The ending rank is the first-partition block number, and the starting rank is $F+1$ minus the second-partition block number. Each blue step in physical order strictly increases both block numbers, proving the upper bounds. The first point of first-partition block $i$ lies in second-partition block $i$. The last point of second-partition block $i$ lies in first-partition block $i$. Indeed, on writing $A_i,B_i$ for cumulative block sizes, one has $A_i-B_i=d-1-t$ for $2\le i<F$, $A_1-B_1=d-t$, and $A_F=B_F=L$. Each first point $A_{i-1}+1$ and last point $B_i$ therefore belongs to the intersection of the two blocks of index $i$. The chain of first points realizes the stated ending ranks, with its final point replaced by any vertex of the same first block. The chain of last points realizes the starting ranks by the reverse argument. In particular exactly $t<m$ vertices start an $F$-path and exactly $t<m$ end one.

**Local restrictions.** Every red edge fits in $d$ consecutive positions. A linear red $m$-nest would require $2m=d+1$ positions under its outermost edge. The red graph also avoids the cyclic $d$-nest, whose middle edge would have at least $d-1$ selected vertices on each open side, and therefore avoids a cyclic $2m$-nest. On a clockwise blue path, every consecutive pair lies in different first-partition blocks. Such a path visits each block at most once except that its initial block may be split between its two ends, so its order is at most $F+1<2F-1$ for $F\ge3$. A red clique is contained in one block of one partition: if two of its vertices have different first-block indices, they share a second block, and any vertex outside that second block cannot share both different first indices. The only full red cliques are the size-$d$ block in each partition. These two blocks overlap. In particular neither two separated full antichains nor three disjoint full antichains occur in the local blue reachability order.

**A weaker sufficient condition at a join.** In each of two disjoint lists suppose a prefix contains a red clique of $c\ge m$ starting vertices of rank at least $g$, and a later suffix contains at least $e\ge1$ ending vertices of rank at least $f$, with $f+g\ge b$. Allow $c,e$ to differ between the lists. If at each clockwise join the preceding end count and following clique size sum to at least $2m$, the two lists give a cyclic red $2m$-nest. At one join take $h=\min(e,c,m)$ preceding ends. Their cross edges to the entire following clique are red. Pair these $h$ ends oppositely to the last $h$ of the clique. The remaining $c-h$ clique vertices lie inside and give the remaining $m-h$ edges, since $c+h\ge2m$ when $h<m$. The two join nests use disjoint intervals. This condition uses one narrow ending witness when the following broad clique has size $d$.

In the displayed examples the second-partition block of size $d$ consists of starts of rank $F-1$ and occurs before the last first-partition block of size $t$. Hence two such intervals in a putative global avoiding coloring satisfy the sufficient condition with $c=d,e\ge1,g=F-1,f=F$. The examples obstruct the numerical demand at the narrow threshold. The question of finding suitably placed broad cliques or adequate substitutes on arbitrary shallow 15-lists remains open.

## A pair on which all rank-forced cross edges still fall short

At $m=3,b=7$ take the following two sets of exact ending and starting ranks, identified among the seven-window investigation's height-four candidates.

| List | Ending ranks | Starting ranks |
|---|---|---|
| First | 111212122233334 | 334332322212111 |
| Second | 112112223233343 | 343332221221111 |

Within each list color an edge from $i$ to later $j$ blue exactly when $f_i<f_j$ and $g_i>g_j$. Across the two lists color a pair $ij$ red exactly when $f_i+g_j\ge7$ or $f_j+g_i\ge7$. Thus every cross edge compelled by an end-to-start rank sum is present in red.

The [small independent checker](check_local_pair.py) verifies those are the actual ranks. Each 15-list has linear red depth two, cyclic blue path order five, and four full antichains. No two full antichains are physically separated and no three are disjoint within either list. The 30-vertex union has maximum cyclic red depth **five**, even using all internal red edges and both directions of compulsory cross edges. Its blue cyclic height is **eight**. Consequently the separate lists and rank-sum cross implications alone do not force a red six-nest. A proof of the low/low exclusion must use an additional constraint, such as a blue-path obstruction that depends on more than one cross edge. A decomposition of the local endpoints into smaller red cliques and more flexible reversed pairs alone cannot yield the six red edges on this input.
