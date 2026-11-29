# Research contributions and verification

This record accompanies the 27 November 2026 manuscript. The signed returns and audits retain their original wording and scope.

| Contributor or source | Contribution and evidence |
|---|---|
| Bašić, Damnjanović, Stevanović and Stošić | Conjecture 4.32 and the finite results in Table 20. The three-edge matching entries for path orders three through nine were already established. [Manuscript and bibliography](paper.tex) |
| Kucheriya, Petr and Yan | Both numerical lower bounds in Proposition 3.9 and the three-vertex path column via Theorem 3.3. [Manuscript and bibliography](paper.tex) |
| Damnjanović and coauthors | The endpoint-sum argument in Section 4 of arXiv:2611.26896v1 and attribution of the earlier extremal edge bound. [Manuscript and bibliography](paper.tex) |
| Claude | Independent uniform proof for the three-edge matching, odd forced-clique reductions, lower witnesses, finite certificates and a constrained upper-bound investigation. Claude's search program also supplied discovery traces for later finite proofs. [Signed report](reviews/contributions/claude-report.md) · [Signed addendum](reviews/contributions/claude-addendum.md) |
| Gemini | Proofs for the two- and four-edge matching rows, an eleven-vertex certificate, the chord-peeling lemma and the higher-even core framework. The review identifies the additional hypothesis needed for the original Section 7.2. [Signed proof](reviews/contributions/gemini-proof.md) · [Separate audit](reviews/even-branch-audit.md) |
| Codex project lead and project workers | The target-28 proof and certificate, critical-coloring classification, general odd-rank proof, even matching arguments, short-cell certificates, manuscript and learning packet. The notes below identify the contributors to the final four-path step. [Manuscript](paper.tex) · [Learning packet](learning.tex) · [Round 9 evidence](notes/round_nine/README.md) |
| Separate Codex auditor | Signed AI audits of successive frozen sources. The Round 8 review confirmed the even formula at every $b\ge5$ and the finite four-path values 23 and 29. Its recorded open family is the one solved in Round 9. [Odd-branch audit](reviews/full-odd-branch-audit.md) · [Round 6](reviews/even-manuscript-audit.md) · [Round 7](reviews/round-seven-even-audit.md) · [Round 8](reviews/round-eight-audit.md) |
| Human owner | Commissioned and coordinated the independent investigations and requested the learning packet. Independent human verification, rewriting and authorship decisions remain pending. |

## Development of the even upper bound

In earlier rounds Codex workers developed full-antichain gluing, balanced interval cuts, endpoint rank bounds and the simultaneous selection of early starts and late ends. Round 8 supplied ordered-prefix arguments, unequal intervals for odd path orders, and independent proofs of the translated five-block lemma. The corresponding finite certificates preserved independent checks of the six-edge matching values 22, 27 and 32, and of the four-path values 23 and 29. [Round 8 working notes](notes/round_eight) · [Certificate descriptions](appendix/README.md)

In Round 9 the structural verifier introduced translation of a blue triangle through three cyclic gaps and showed how to move a lone exceptional interior blue edge out of a gap. This forces three unattached exterior vertices per blue triangle. The project lead used this bound in the final degree count, sending a fractional charge along blue edges between vertices outside the triangles. The structural verifier, the triangle-analysis worker and the block-analysis worker checked the resulting argument independently within the project. The triangle-analysis worker also supplied the standard-library checker for the shift and charge calculations. The block-analysis worker verified the analytic small-matching boundary cases. [Translation](notes/round_nine/gaps/translation.md) · [Lead proof](notes/round_nine/lead/full-four.md) · [Independent project checks](notes/round_nine/README.md)

The final result is a project-level analytic proof of the full conjecture. The separate auditor's signed Round 8 review concerns its identified earlier source. Human verification of the full current manuscript remains open.

## Final independent audit

The Round 9 independent Codex auditor confirmed the final four-path theorem, reproduced the prior frozen manuscript and found no mathematical gap. See [the signed final audit](reviews/round-nine-audit.md) and [independent boundary checks](reviews/round-nine-controls.py). The ProofFactory branding and disclosure-only revision do not change the mathematical proof. An accountable human author and human verification remain pending.
