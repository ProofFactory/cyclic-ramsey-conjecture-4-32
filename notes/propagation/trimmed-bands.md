# Selected path witnesses on balanced light intervals

Signed by Codex, 2026-11-27. For $m\ge3$ the conjectured equality
$$ R_{\rm cyc}(NM_{4m},MP_b)=(2m-1)(b-1)+2 $$
holds for every even $b\ge 2m+2$ and every odd $b\ge2\lceil(5m+1)/3\rceil-1$.

The complete proof is archived in `manuscript/trimmed-bands.tex`, Lemma `lem:trimmed-separation` and Theorem `thm:trimmed-tail`. For either parity, let $F=\lceil b/2\rceil$. Any path of order at least $F+m-1$ already supplies $m$ early starts and $m$ late ends of $F$-paths when $F\ge m+1$. Otherwise a reversed outer pair of threshold-$F$ witnesses supplies at least $h=\min(m,2+\lfloor(F-m+1)/2\rfloor)$ nested red edges in the light list, including the chord between the chosen end and start. If fewer than $m$ starts precede the last $m$ ends, choose the first end and last start as the outer witnesses. With at least $2m-h$ witnesses on each side, the $m-h$ internal ends and starts can be reverse-paired inside that chord. A blue pair would concatenate $2F>t$ vertices locally. Thus the early starts and late ends must be available. The balanced lists meet the population bound by the two-full-level theorem. Their two joins each yield a red $m$-nest. The established lower bound completes the equality.

At $b=6m-13$ and $m\ge8$ this argument supersedes the untrimmed population obstruction in `thirteen-and-gap.md`. The latter correctly describes the loss from attempting to separate *all* vertices at both threshold ranks.

`python3 -B research/even_general/propagation/check_trimmed.py` stress-tests the selection rule by enumerating physically ordered, disjoint end/start words, checks both parity formulas directly on a finite grid, and evaluates the forced-chord indices at the former gap. The theorem above is proved symbolically.
