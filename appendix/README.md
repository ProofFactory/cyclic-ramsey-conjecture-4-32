# Reproducing the finite checks

The main theorem now has an analytic proof for every matching size and path order in Conjecture 4.32. The checks in this appendix reproduce finite examples, archived cell proofs and calculations used to verify particular lemmas. From the source-distribution root run `python3 -B replay.py` for the complete sequential replay. The following command runs only the original four-part checker.

With Python 3.8 or later, run this command from this directory.

```sh
python3 -B verify.py
```

The script uses only the Python standard library and the two files in `data/`. It runs the checks sequentially. It reads each certificate file one line at a time, verifies its SHA-256 digest, and retains at most 2,043 clauses for proof checking.

Expected output:

```text
Balanced ranks verified on 6517 words.
Four-vertex path and separated-neighborhood checks passed on 3558 graphs.
Peeling equivalence checked on 32894 graph inputs.
NM8 versus MP4 verified: 1980 clauses, 63 RUP additions, 1109 hints, empty clause 2043.
```

## Scope

1. **Balanced ranks.** The script constructs the cuts and rank groups, tests the weak inversion condition on each paired edge, and reads the cyclic endpoints of each combined matching to verify that some rotation is a palindrome. It checks every word of length at most 6 on four ranks, at most 4 on five ranks, and at most 3 on six ranks. Sixteen additional words exercise longer inputs and alphabets through nine ranks.
2. **Four-vertex path bound.** Every labeled blue graph of orders 2 through 6 is considered. On each graph avoiding a blue cyclic four-vertex path, the script finds the prescribed cliques inside the first-to-last neighbor arc and its complement for every ordered blue edge. It checks their combined red matching and all fixed endpoint-sum classes directly. Sixteen additional deterministic path-free graphs on 10 and 16 vertices exercise the bound at matching sizes 3 and 5.
3. **Peeling.** An edge survives if each of its two open complementary arcs contains a red edge. Direct matching enumeration checks that a red cyclic matching of size \(k\) exists precisely when the surviving graph contains one of size \(k-2\), for \(3\le k\le\lfloor n/2\rfloor+1\). The test covers every labeled graph on six vertices, plus explicit nested matchings, complements, and deterministic edge sets on eight vertices. The general proofs of these first three claims are given in the manuscript.
4. **The finite \(NM_8,MP_4\) endpoint.** The files in `data/` are byte-for-byte copies of the CNF and LRAT submitted in Gemini's signed calculation, Section 1, Theorem 1, under `research/gemini/exact/` in the research archive. Their total size is 31,897 bytes. An edge variable equal to true means red. The script reconstructs the literal clauses on eleven vertices by taking four reflections of every eight-vertex support and four choices of a missing perimeter edge on every four-vertex support. It checks the entire DIMACS clause multiset. For each LRAT addition it assumes the clause is false, requires each listed premise to force one literal in order, and requires the final premise to give a contradiction. The last added clause is empty. This proves the upper bound 11 for this endpoint; the manuscript supplies a lower coloring on ten vertices.

## File identity

| File | SHA-256 |
|---|---|
| `verify.py` | `8d304c6e8ca7bfeb22cc73c264e498c9a992c8a5bdf55b66682706ccabb53fc0` |
| `data/nm8_mp4_n11.cnf` | `5a7a7fa14c5c64e7d4d2bf9e890f6d6ab3f30e27c3eb60127114411a5300c197` |
| `data/nm8_mp4_n11.lrat` | `fbb9d23f92c8ccd9449c2273485a6b7d393de81dd26469a1999e0ea7d244f92f` |

## Original target and critical colorings

From the root of the source distribution, `python3 -B replay.py` also regenerates the 28-vertex input and LRAT proof in a temporary directory, compares both files byte for byte, and replays the supplied proof. The checker verifies all 20,475 quartets in 735 rotation classes, 6,615 red pattern clauses, 411 blue pattern clauses, 736 RUP additions, and all 296,010 six-sets on the 27-vertex witness. The longest blue path in that witness has 9 vertices. The mathematical premise for this finite reduction is the four-clique forced by 28 vertices in at most nine red ranks. The separate critical-coloring enumeration has search-tree sizes 5, 15 and 91 and returns respectively 3, 1 and 1 labeled solutions for path orders 3, 4 and 5.

## Higher-even local proofs

Run `python3 -B check_even.py` in this directory. The checker verifies the exceptional threshold count on 30,452 parameter profiles for m from 2 through 7, and reconstructs the forced linear nest in 3,618 concrete orders for m=2,3 using only the guaranteed red chords. The second test uses a four-vertex red block, one longest-path start and one end, and two distinct paired near-longest paths. It checks 36 orders times all 65,536 assignments of the permitted endpoint-to-block edges. Of the 2,359,296 configurations, 2,244,608 have disjoint red nests and all other 114,688 have the required blue closure. These are checks of the local claims. The rank and path arguments in the manuscript supply their global hypotheses.

## Full antichains and sliding cuts

`check_full_ranks.py` enumerates every forward blue graph on one to five ordered vertices and computes the transitive closure. It directly compares the existence of a two-vertex transversal of maximum antichains with the absence of three disjoint maximum antichains (1,099 inputs). It checks the exact inversion depths of the binary interleaving example at m=2 through 12. `check_balanced_split.py` tests the circular-interval construction on 7,232 graph inputs, including changes of status and odd cycles in which every larger half is nonshallow. `check_round_seven.py` uses the sufficient inequalities in `check_band_ranges.py`, verifies the extra shell orders at m=3 through 15, and independently reconstructs the unique (6,8) pair under the one-direction test for shallow intervals of orders 25,26. It applies the shared-endpoint relation to reject that pair. These counts are local tests of the proved lemmas. A failure of the sufficient inequalities to decide a smaller order would leave the corresponding Ramsey number undetermined by that test.

## Two-direction cyclic separation

From the source root, run the default replay or run the two-stack checker directly in this directory. For each of 15 boundary orders at matching half-sizes 3 through 7, it exhausts the admissible path-height pairs and tests the ordinary join, separated rank bands, and the cross-edge construction with an inner rank clique. The lone surviving pair of heights 12,14 at half-size five and path order 19 is excluded by deleting the same endpoint from opposite intervals in the manuscript. For every half-size at least eight, five symbolic rows reduce to 23 affine cases. The checker tests the initial values and successive differences. The archived parity-tail derivation proves the dependence is affine after the substitutions. No external solver is needed.

The six small historical scalar models and their independent direct checker are under notes/two_rank in the distribution. Their assumptions and omissions, including the distinction from an actual edge coloring, are specified alongside them.

The exceptional height-two zero-excess case at half-size three, path order five is checked by notes/two_rank/height_three.py. It enumerates 16 positions for the short-side membership sets, 16,632 forward words, and the 400 resulting forward/backward word pairs. For the unique pair surviving the shallow-depth filters it verifies four explicit red nests that force the edges of one blue five-vertex path. This is an exclusion under the two-rank and zero-excess hypotheses; the unrestricted upper bound at 22 has both the five-block analytic proof and the independent certificate in the five directory.

## Additional 37-vertex refutation

The eight directory contains a standard-library Python verifier, the trimmed DIMACS input, an ordered LRAT refutation and the signed mathematical input audit. Its default replay checks the semantics of every input clause and every step of the proof. The surviving 3,676 clauses concern red nesting depth and blue path height on physical intervals. The proof uses 1,116 additions and 17,312 ordered hints. The separate analytic argument in the paper needs no finite certificate.

## Uniform parity thresholds

The earlier higher-even parity theorem selects the required number of early starts and late ends by extending a forced red stack with unused interior witnesses. The complete proof works for every matching half-size. The supplemental check in notes/propagation/check_trimmed.py enumerates 72,072 configurations of ordered witnesses and verifies the displayed arithmetic on 11,809 parameter choices through half-size 100. The default replay runs it together with the independent 37-vertex certificate and the archived scalar countermodels.

The five, six and seven directories give the 22-, 27-, and 32-vertex proof replays. All run sequentially in the default runner. The round-eight notes include supplementary checks for odd critical cycles, a shared center at path order four and a pair of 15-intervals. The discovery note at five has an editorial correction on the realization of the published numerical lower bound.

The four directory covers the unconditional upper bounds 23 and 29. Its streaming verifier imports the geometric-axiom checker from the neighboring five directory, then validates the ordered hints with packed clause storage. All five short upper bounds are in the default replay.

## Final triangle translation and degree charge

The Round 9 checker is included in the default replay. To run only that checker from the source root, use

~~~sh
python3 -B notes/round_nine/triangles/check_closure_audit.py
~~~

* It inspects all 3,166 blue four-path-free colorings on six labeled cyclic positions. In 2,076 tests of an individual gap vertex, it verifies the endpoint exclusions for a blue triangle and the red adjacencies in a gap when that vertex attaches to the opposite triangle vertex. It also checks disjointness of distinct blue triangles.
* It tests the choice of a bounding anchor with one exceptional internal blue pair for all gap sizes from two through 24, a total of 2,300 configurations. For matching half-sizes from two through 12 it tests 10,659 individual translations. In all 3,113 starting configurations the defect eventually reaches the boundary. Along the way the script checks the entering vertex, the changing gap memberships and the absence of a reflected blue pair.
* It computes actual blue degrees, triangle incidences and charge transfers using exact rational arithmetic on 47 controls consisting of a star with zero or more disjoint triangles. A 77-vertex control exercises positive total excess, with $X=1$ and $h=195$. These graphs check the local charge inequalities under their stated assumptions. The signed mathematical proof supplies the additional hypotheses for the Ramsey contradiction. [Independent project audit](../notes/round_nine/triangles/independent-closure-audit.md)

Expected output:

~~~text
Checked 2076 gap vertices in 3166 four-path-free six-vertex colorings.
Checked 2300 augmented defects and 10659 shifts ending in 3113 boundary hits.
Verified charges on 47 star controls and a 77-vertex control with X=1, h=195.
~~~

The signed Round 9 notes retain their original project paths. The portable index links to their copies and the analytic theorem inside this distribution. [Round 9 index](../notes/round_nine/README.md) · [Final four-path proof](../four-uniform.tex)
