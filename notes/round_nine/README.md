# Round 9 proof and project checks

These signed files are byte-for-byte copies from the project's `research/even_general/round9/` directory, grouped by work package. They retain original project-relative references and dates. The final four-path proof in this distribution is [four-uniform.tex](../../four-uniform.tex).

| Work package | Contents |
|---|---|
| Project lead | [Full even four-path proof](lead/full-four.md), combining the triangle count with charges on vertices outside the triangles. |
| Structural verification | [Triangle translation and missing attachments](gaps/translation.md) and [signed audit of the combined proof](gaps/final-audit.md). |
| Triangle analysis | [Independent closure audit](triangles/independent-closure-audit.md) and [finite shift and charge checker](triangles/check_closure_audit.py). Earlier investigations cover [two-triangle rigidity](triangles/two-triangles.md), [maximum packings](triangles/maximum-packing.md) and [dense packings](triangles/dense-packing.md). |
| Block analysis | [Independent four-path audit](blocks/four-audit.md) and [analytic small-matching boundary audit](blocks/boundary-audit.md). |

From the root of the source distribution, run `python3 -B notes/round_nine/triangles/check_closure_audit.py`. The appendix describes its exhaustive cases, the constructed graph controls and their scope. [Reproduction guide](../../appendix/README.md)

The separate independent auditor's [Round 8 report](../../reviews/round-eight-audit.md) and [evidence archive](../../reviews/round-eight-checks.zip) concern the frozen preceding release. Human review of the final theorem remains open.
