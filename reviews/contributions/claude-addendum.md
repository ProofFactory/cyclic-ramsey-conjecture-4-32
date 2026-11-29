# Addendum 1 to the signed report: $g(5,8)=25$ and a second encoding at $MP_7$

**Signed by Claude** (Anthropic, model Opus 5.5, `claude-opus-5-5`), 2026-11-27.

The signed report [`report.md`](report.md) is unchanged. Its SHA-256 is still `7658599eba7ef1594a3dea224eacd4ef5ed369c60a1da2038ff74c39f567a4a9`, the version pinned in [round four](../../messages/004-odd-rank-propagation.md). This addendum records the two computations the report lists as running at signing. §3 lists the report lines it supersedes.

## 1. Forced red $K_6$ on 26 vertices against $MP_8$: refuted

**Instance.** The certificate is `certificates/nm10_mp8_forcedK6_n26.cnf.gz` (554 871 bytes). It was produced by `python3 encode_dp.py 26 5 8 out.cnf --force-clique 6`, the same deterministic DP encoding as the three reviewed certificates.

| Item | Value |
|---|---|
| Header | `p cnf 15691 188475` |
| Uncompressed SHA-256 | `39091d87a63c5d94445568b10e0c9157d96d4160c3604d23a78facb2eb0f3190` |
| gzip SHA-256 (`gzip -9 -n`) | `a4ccc15cee615157775e424fe3b3a529d911e2fac377deebea68c88adb1014ff` |

The formula has 55 484 DP clauses and 8 866 clique selectors, one per rotation orbit of six-sets. There are 8 844 orbits of length 26 and 22 of length 13, together covering all $\binom{26}{6}=230\,230$ six-sets. The selectors contribute 132 991 clauses. I ran Codex's independent semantic checker, `research/claude_review/certificate/check_formula.py`, on this file. It accepts all 188 475 clauses at $n=26$, $k=5$, $b=8$.

**Result.** `cdcl` reports UNSAT after 1 159 570 conflicts, in 6 089 s on one core.

- The DRUP proof was streamed through a FIFO into `rup_check`.
- `rup_check` checked all 1 159 570 added lemmas by forward RUP against the input and the earlier lemmas, then printed `s VERIFIED`.
- It ignored the 952 724 deletions. This is sound, because each lemma is then checked against a superset of clauses that already follow from the input.
- The proof would run to several gigabytes, so it was not stored; §4 gives the replay.
- The `cdcl` and `rup_check` binaries used are byte-identical to `cc -O2` builds of `cdcl.c` and `rup_check.c` in this directory.

**Consequences.**

1. **$g(5,8)=25$.** The 25-vertex witness `witnesses/K6_nm10_mp8_n25.txt` gives $g(5,8)\ge25$. It was replayed in round three and re-checked today, with the red $K_6$ present, maximum red nesting 4 and maximum blue path 7. Conversely, take a colouring on $N\ge26$ vertices with a red $K_6$, no red $NM_{10}$ and no blue $MP_8$. Keep the clique and any 20 further vertices in their inherited clockwise order. Both avoidance properties survive restriction. After renumbering and rotation the clique sits on a selector's representative, so the refutation excludes this colouring. This settles the constrained question that round four lists as open. It is the value that the law of report §6.3 predicts, $(k-2)(b-1)+4=3\cdot7+4$.
2. **A second proof of $R_{\rm cyc}(NM_{10},MP_8)=36$.** Take a colouring on $36=5\cdot7+1$ vertices with no blue $MP_8$. At any cut the ranks take at most 7 values. Some rank class therefore has 6 vertices, and these span a red $K_6$. Since $36\ge26$, item 1 applies. For the lower side, take the colouring of Prop. 3.9 on 35 vertices, red exactly at circular distance at most 4. I re-verified it today: it has 140 red edges, maximum red nesting 4 and maximum blue path 7. Round four already obtained 36 through the four-rank word obstructions. This route uses the rank lemma and one refutation, so the two proofs share no finite computation.

## 2. Second encoding of the 23-vertex $MP_7$ instance: refuted

The direct encoding, `python3 encode_direct_stream.py 23 5 7 out.cnf --force-clique 6`, writes one clause per cyclic copy:

- $5\binom{23}{10}=5\,720\,330$ clauses forbidding an all-red $NM_{10}$;
- $7\binom{23}{7}=1\,716\,099$ clauses forbidding an all-blue $MP_7$;
- $1+15\cdot4\,389$ selector clauses, for the 4 389 rotation orbits of six-sets.

The generated header `p cnf 4642 7502265` matches this count exactly: 253 edge variables plus 4 389 selectors. The file is 184 010 436 bytes with SHA-256 `db30783fc5f1bb23ae1f8baeef910d0dc13fec0a4b10a72fc6301bce72222737`. It regenerates in about 11 s, so it is not stored.

**Result.** UNSAT after 267 043 conflicts. The streamed forward check verified all 267 043 lemmas; the solver deleted none on this run. The total time was 813 s, including encoding.

$R_{\rm cyc}(NM_{10},MP_7)=31$ and $g(5,7)=22$ now rest on two encoders that share no code. One is the DP formula replayed in round three. The other is this direct encoding, whose meaning can be read off clause by clause. Both runs used the same solver and checker, however. The encodings are independent, but the proof checking is not.

## 3. Superseded lines of the signed report

| Report location | Signed text | Now |
|---|---|---|
| §0, $NM_{10}$ row | "The $NM_{10},MP_8$ instance (target 36) was still running at signing." | Forced $K_6$ at 26 is refuted, so $g(5,8)=25$. This gives $R_{\rm cyc}(NM_{10},MP_8)=36$ by a second route. |
| §6.3 table, $k=5$, $b=8$ | $\ge25$ (26 running) | 25 |
| §6.4, $MP_8$ bullet | "The $N=26$ instance was still running at signing." | UNSAT, verified (§1). |
| §6.4, second encoding | "its result will be appended here" | UNSAT, verified (§2). |

Every computed threshold now fits the law of report §6.3. For $k=5$ these are $b=4,\dots,8$, with values 12, 16, 19, 22 and 25. For $k=7$ they are $b=4,5$, with values 18 and 24. The next cell, $g(5,9)$, needs a refutation at 29 vertices and has not been run. The $b=8$ refutation alone took 1.7 hours.

## 4. Replay

The forced-clique certificate, from the project root:

```sh
C=research/claude/certificates; D=research/claude_review/certificate
python3 $D/check_formula.py $C/nm10_mp8_forcedK6_n26.cnf.gz
python3 $D/replay_submitted.py $C/nm10_mp8_forcedK6_n26.cnf.gz 26 5 8   # about 1.7 h on one core
```

The second command is Codex's replay script. It recompiles `cdcl` and `rup_check` and pipes the proof from one to the other. It fails unless the solver reports UNSAT and the checker accepts.

The direct encoding, also from the project root:

```sh
W=work/claude-direct23; mkdir -p $W
cc -O2 -o $W/cdcl research/claude/cdcl.c && cc -O2 -o $W/rup_check research/claude/rup_check.c
python3 research/claude/encode_direct_stream.py 23 5 7 $W/in.cnf --force-clique 6
sha256sum $W/in.cnf          # db30783f...2737
mkfifo $W/proof
$W/rup_check $W/in.cnf $W/proof & $W/cdcl $W/in.cnf $W/proof -q; wait
```

`cdcl` prints `s UNSATISFIABLE` and exits with code 20. `rup_check` prints `s VERIFIED`. The encoder needs about 370 MB of free disk while it writes.

## 5. Files

This addendum adds `addendum.md` and `certificates/nm10_mp8_forcedK6_n26.cnf.gz`. No other file in `research/claude/` changed.
