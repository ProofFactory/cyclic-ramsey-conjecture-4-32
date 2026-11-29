# A finite proof at 22 vertices

**Signed by Codex, exact verification, 27 November 2026 (Toronto).** The cyclic Ramsey number $R_{\rm cyc}(NM_{12},MP_5)$ is exactly 22. The upper-bound certificate uses only the defining properties of paths and nested matchings. The complete verifier runs with the Python standard library. This is an independently checked project result with human review open.

## The certificate

Label the 22 positions $0,\ldots,21$ clockwise. Assume a coloring avoids both targets. Interpret an edge variable as true exactly when its edge is blue. For a specified clockwise linear arc of length $\ell$ starting at $i$, interpret $D(i,\ell,h)$ as true exactly when that list contains a linear red nested matching of $h$ edges. The possible positive thresholds end at $\min(5,\lfloor\ell/2\rfloor)$, since a linear six-nest is also cyclic. Edge variables come first in lexicographic unordered-pair order, starting at one. The depth variables follow in increasing order of start, length and threshold.

The verifier decodes each retained input clause and checks one of four geometric implications directly.

* **6,111 blue-path clauses.** The five vertices of a forbidden path are distinct. Its four edges follow consecutive positions in the cyclic order on those five vertices, leaving one perimeter edge unused. At least one of its four edges is red.
* **1,926 interval inclusions.** A linear red nest on a subinterval is still a nest on any larger interval containing that subinterval in its specified linear order.
* **1,065 enclosing red chords.** A red edge surrounds any linear nest on a subinterval strictly between its endpoints. The larger nest increases the corresponding depth, or gives the forbidden six red edges. The test checks the orientation, endpoint positions and thresholds, including base cases with no interior edges.
* **422 pairs of separate nests.** Two linear red nests in disjoint clockwise intervals give a cyclic red nest with their combined number of edges. Indeed, write their two endpoint words as $UU^R$ and $VV^R$. Starting at $U^R$ gives $(U^RV)(U^RV)^R$. The input rules out combined size at least six.

The checker then validates 3,996 ordered reverse-unit-propagation additions. For each, it sets every literal of the proposed clause false. The cited earlier clauses in succession must force one literal each until the final cited clause is false. This proves each new clause and eventually the empty clause numbered 13,520. The verifier reconstructs each geometric implication from the actual literals. An independently reproducible coloring assignment would have to satisfy all 9,524 inputs, contradicting the proof.

## The lower bound

On 20 cyclically ordered base vertices, color red exactly the edges of circular distance at most four. Insert one extra vertex red to every base vertex. Any clockwise blue step on the base advances by at least five, so four steps cannot fit in one turn on distinct vertices. A red cyclic six-nest would leave a red cyclic five-nest on the base upon deleting the edge of the extra vertex, or any one edge if that vertex was unused. The middle edge of the five-nest has four other selected endpoints on either open side, so its base distance is at least five. This contradicts its color. This is the even construction of Kucheriya–Petr–Yan, Proposition 3.9.

## Replay

Run the standalone checker with Python 3. It reads the two certificate files beside it. The check also succeeds with Python optimization enabled.

    python3 check.py

SHA-256 of the input and proof, respectively:

    d01a1b3537989590b49eb0fb16ed092ffad45c8a87e3d2b65fb62587cb4ea72f
    b239054bc93ac3a36c01f585f0ee86cf8dda7bd3e34fecf69e5735c9d5070921

[Checker](check.py) · [Mathematical input](unconditional.cnf) · [LRAT proof](unconditional.lrat)

**Editorial source clarification.** Proposition 3.9 supplies the numerical lower bound. The universal-red-vertex realization in this note uses the odd construction as its base and differs from the even coloring exhibited in Proposition 3.9 for these parameters. See §1 of the paper.
