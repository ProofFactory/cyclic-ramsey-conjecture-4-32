# ProofFactory: Nested matchings against monotone paths in cyclic Ramsey theory

**Status:** Research manuscript with independent AI audits; human verification and author accountability are pending. This is not an announcement of a peer-reviewed result.

- [Read the paper (PDF)](cyclic-ramsey-manuscript.pdf)
- [Read the human-verification guide (PDF)](human-verification.pdf)
- [Final independent AI audit](reviews/round-nine-audit.md)
- [LaTeX source](paper.tex)
- [Contributions and disclosure](CONTRIBUTIONS.md)


This 27 November 2026 research manuscript gives an analytic proof of Conjecture 4.32 of Bašić, Damnjanović, Stevanović and Stošić. For a matching with $k\ge1$ edges and a clockwise monotone path on $b\ge3$ vertices, the cyclic Ramsey number is $k(b-1)+1$ for odd $k$ and $(k-1)(b-1)+2$ for even $k$. The lower bounds are due to Kucheriya, Petr and Yan. The original entry $R_{\rm cyc}(NM_6,MP_{10})$ is 28. The final four-path argument gives $R_{\rm cyc}(NM_{24},MP_4)=35$ as one instance.

The proof for even matching size and four path vertices translates a blue triangle one vertex at a time. It shows that at least three vertices outside each triangle have no blue edge to it. A degree count and a charge sent along blue edges between vertices off triangles contradict this requirement. The earlier arguments handle odd matching sizes, the three-path column, and even matching sizes against paths on at least five vertices. The manuscript also classifies the critical colorings in the three-edge matching row. [Four-path proof](four-uniform.tex) · [Signed project audit](notes/round_nine/gaps/final-audit.md)

## Build the paper and learning packet

Use TeX Live with pdfLaTeX, latexmk and the packages listed at the beginning of each main file. Run the following commands from this directory. The recorded source date is 27 November 2026 UTC.

~~~sh
export SOURCE_DATE_EPOCH=1795737600
mkdir -p build
latexmk -pdf -halt-on-error -interaction=nonstopmode -outdir=build paper.tex
latexmk -pdf -halt-on-error -interaction=nonstopmode -outdir=build learning.tex
~~~

The outputs are `build/paper.pdf` and `build/learning.pdf`. Both source files include their references. The build runs offline.

## Replay the checks

From this directory run

~~~sh
python3 -B replay.py
~~~

The runner uses the Python standard library and executes each checker sequentially. It regenerates the original 28-vertex certificate, checks the 27-vertex witness and replays the archived proofs of individual cells. It also tests the structural lemmas, the five-block argument and the final triangle translation and degree charge. The general theorem has an analytic proof for every parameter. The appendix identifies the hypotheses and finite range of each computational check. [Reproduction guide](appendix/README.md)

To check just the final four-path argument’s finite controls, run

~~~sh
python3 -B notes/round_nine/triangles/check_closure_audit.py
~~~

## Review status

Three signed project-level AI reviews checked the Round 9 four-path proof, including the single exceptional blue edge, the direction of translation and the degree calculation. A further review checked the analytic arguments at the smallest even matching sizes. The separate independent auditor confirmed Round 8 and then independently reviewed the final Round 9 four-path theorem; the final audit found no mathematical gap and reproduced the pre-branding source. See [Round 9 audit](reviews/round-nine-audit.md). Independent human verification and rewriting remain pending. [Project evidence index](notes/round_nine/README.md) · [Signed Round 8 audit](reviews/round-eight-audit.md) · [Contributions](CONTRIBUTIONS.md)

Optional independent audit packages are under `reviews/`. The [Round 8 evidence](reviews/round-eight-checks.zip) goes with its frozen source hash. The [Round 7 audit](reviews/round-seven-even-audit.md) records the earlier parity thresholds. To reproduce the [full odd-branch audit](reviews/full-odd-branch-audit.md), extract `reviews/full-odd-branch-checks.zip` to a separate directory and run its `python3 -B replay.py` there with a C++17 compiler on Linux. It tests 5,592,405 rank words and all path-free labeled graphs through order nine. Its optional six-block check also requires libisl. The earlier 22-page manuscript audit and its native checkers are archived in `reviews/even-manuscript-checks.zip`.

The learning packet supplies examples, exercises and a review ledger for a reader developing their own verification. Signed working papers retain their original project paths and record the state of the research when signed. The distributed files and hashes are listed in `SHA256SUMS`. Any authorship or submission decision belongs to the human owner.

## Release and authorship

ProofFactory is the project label and draft byline. The source and PDF differ from the audited release only in the byline/metadata and updated disclosure of the final independent audit. The mathematics has not been changed. A human owner must personally verify the proof, assume responsibility for its contents, and comply with applicable venue authorship and AI-disclosure rules before submission. No license has been selected; choose a release license before granting reuse rights. No public submission has been made by the assistant.

## ProofFactory package checks

The branded PDF was rebuilt successfully. The full sequential replay ended with “All manuscript checks passed,” and the final independent boundary checker also ran successfully. The SHA-256 manifest below identifies this release rather than the original frozen audit package. The original audit reports retain their historical hashes.
