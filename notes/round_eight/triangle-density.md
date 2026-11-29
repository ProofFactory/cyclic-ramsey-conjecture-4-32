# A nearly complete pair of triangles at bounded triangle count

**Signed by Codex, project lead, 27 November 2026 (Toronto).** In a hypothetical four-path counterexample at order n=3k−1 with even k, let t≥2 be the total number of blue triangles. If k≥2t²+t+3, there are two alternating triangles with all three possible blue edges between them such that each of these triangles misses at most one attachment from all vertices outside it. This gives a uniform reduction even if t grows with k. The six-gap clique restrictions from the [structural argument](three-triangles.md) then follow. They force two more disjoint triangles, but for general t both may already be among the t counted.

Let U be the vertices not on any triangle, y=k−t, so |U|=3y−1. A point outside a triangle is eligible to attach only to its opposite vertex. All triangles are vertex-disjoint. Between triangles there are at most three edges. Let g be the total deficit from three, summed over unordered triangle pairs. For u in U write δ(u)=t minus the number of its blue neighbors in triangles, let h be the sum of these deficits, and x(u)=deg(u)−k. Write L for the number of negative x. The sum of all triangle-vertex degrees is exactly t(n+3)−h−2g (count the six internal incidences per triangle, the pairs of triangles twice, and each normal attachment once). The endpoint-sum bound gives average degree at least k, whence
\[
 X=\sum_U x(u)\ge h+2g-2t.
\]
On any blue U-edge the sum of its endpoints' x-values is at most zero, since their full neighbor cliques occupy disjoint intervals. Two vertices with nonnegative x cannot be blue neighbors because k is even. Using d_U(u)=y+x(u)+δ(u), summing over all blue U-edges gives
\[
 0\ge yX+\sum_U(x^2+\delta x)\ge(y+1)X+2L-th.
\]
Here x²+δx≥|x|−tδ for integers x and 0≤δ≤t: for x=−v<0 this reduces to v(v−1)≥δ(v−t), immediate for v≤t and for v>t. Each nonnegative vertex needs at least y internal neighbors, all negative. Each negative vertex has at most y−1+δ internal neighbors. Hence
\[
 y(3y-1)\le(2y-1)L+h,\qquad 2L\le(y+1)(2t-B)+th,\quad B=h+2g .
\]
If B≥2t−2, substituting the second bound in the first and using h≤B yields a decreasing affine upper bound in B because (2y−1)(y+1−t)>2. Its maximum occurs at 2t−2. Simplification gives
\[
 (y-1)^2\le(t-1)((2y-1)t+2)\le 2yt^2,
\]
which is impossible at y≥2t²+3. Thus B≤2t−3. Distribute the B omissions among the t triangles: a missed possible intertriangle edge charges both triangles, and a missing exterior attachment charges one. At least two triangles have at most one omission. If exactly two do, at least one has zero omissions, since otherwise the total would be at least 2t−2. If at least three do, one has a perfect pair with another since it can miss at most one attachment. These give the asserted perfectly matched pair. Its cyclic alternation follows because the opposite-gap matching is a bijection. No independent external audit of this round has yet been recorded.
