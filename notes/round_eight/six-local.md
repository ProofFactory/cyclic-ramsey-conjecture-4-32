# The 13-vertex ordered lemma and $R_{\rm cyc}(NM_{12},MP_6)=27$

Signed by Codex, 2026-11-27. In any linearly ordered red/blue 13-vertex coloring with no red linear three-nest, three starts of increasing blue three-paths precede three ends of increasing blue three-paths. The statement places no bound on cyclic or linear blue path order. It implies the conjectured value at path order six for matching size six. In a hypothetical coloring on 27 vertices avoiding both targets, the balanced-cut lemma gives two light lists of order 13. Every selected end is red to every selected start across the two joins, as a blue edge would concatenate six vertices. Reverse pairing gives two disjoint red three-nests and hence a cyclic six-nest. Together with the general position theorem this proves every even diagonal $b=2m$ for $m\ge3$.

## Finite ordered lemma

With labels $0,\ldots,12$ every six-set forbids its three ordered mirror edges from all being red. For each increasing triple $(i,j,k)$, blue $ij,jk$ force $i$ to be flagged as a starter and $k$ as an ender. A failure gives a pivot with at most two actual starters strictly before it and at most two actual enders strictly after it. Take the third starter if it exists, or the last vertex otherwise. Choosing flags equal to the actual starts and ends and activating that pivot satisfies the constructed clauses. Conversely flags may only enlarge the actual sets, so a satisfying assignment would indeed exhibit a candidate. No symmetry fixing or external list assumption is used.

The generator and checker `check_six.py` use the Python standard library. The proof `six-local.lrat` records only ordered reverse unit propagation. The original formula has 117 variables and 3,719 clauses. Its saved proof has 506 additions, ending with the empty clause.

Run `python3 -B research/even_general/round8/uniform/check_six.py`. The expected output is `Verified all 13 pivot positions: 117 variables, 3719 clauses, 506 RUP additions.` Optional `--dimacs` regenerates the complete original clauses. The proof's SHA-256 is `50c08c25a92028a5aa5e6928cf64b626af48cda1e427f6586846519ca1232e23`. The untrusted local CDCL solver and antecedent annotator supplied the initial proof; the replay independently reconstructs every clause and every deduction.

There is no reliance on the earlier SAT test with additional forbidden blue six-paths.

In this distribution the checker and proof are both under appendix/six; the uniform analytic proof is in even-path-orders.tex.
