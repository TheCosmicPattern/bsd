# Integral Annihilator Homotopies, the Binary Height Wall & Honda Formal-Group Gains for BSD

Modularity and Gross–Zagier–Kolyvagin close BSD at analytic rank $r \le 1$, while naive finite-carrier approaches at rank $r \ge 2$ collide with four sharp obstructions: Frobenius weight mismatch, quadratic-twist trace flips, determinant blindness to Smith filtration, and the binary height wall. This repository formalizes the exact integral-homotopy and obstruction core in pure-`Init` Lean 4, links the height-$h$ Honda formal-group valuation theorem (`Relational Distinction`) directly to the ordinary ($h=1$) vs. supersingular ($h=2$) elliptic dichotomy, and certifies benchmark curves across ranks `0..4` with live PARI/GP and Arb.

> **Verify everything locally in one command:** `./verify_all.sh` (manifest + live PARI/GP 2-descent, twist, formal-group & Arb Mellin checks with failing twins + pure-`Init` Lean 4 kernel + `tectonic` `0pt` overfull build + `LTX-0` claim-typing gate + SVG Theorem DAG).

---

**Workshop connection.** A determinant reading may fix a scalar while its integral Smith filtration still varies. The [source-arity and exact ambiguity theorem](https://github.com/TheCosmicPattern/axioms/blob/main/axioms/residual_closure.md#source-arity-and-retained-return) gives the corresponding fiber criterion and dimension count over finite fields; the integral and higher-rank BSD obligations remain separate. [Shared atlas](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#when-the-missing-relation-becomes-the-next-calculation).

## 1. The Four Pillars

1. **Integral chain homotopy & Bezout support bound (`Theorem 1`):** Any bounded $\mathbb{Q}$-acyclic free $\mathbb{Z}$-complex admits $dH + Hd = M I$, bounding cohomology support globally to primes dividing $M$ and Bezout-combining multiple certificates to $\gcd_j M_j$. Explicit Smith-vs.-determinant twin: $\operatorname{diag}(1,4)$ vs. $\operatorname{diag}(2,2)$ share determinant `4` yet have distinct minimal annihilators `4` vs. `2`.
2. **Binary height wall & arbitrary-rank Kummer formula (`Theorem 2`):** Every real bilinear pairing on an exponent-2 group vanishes identically (`Theorem H2`), forbidding real Néron–Tate heights from factoring through $E[2]$; conversely, any global annihilator $M$ of $\mathrm{III}(E/\mathbb{Q})$ yields $|\mathrm{III}(E)| = |\operatorname{Sel}_M(E)|/(M^r |E(\mathbb{Q})[M]|)$ at arbitrary rank $r$.
3. **Ordinary ($h=1$) vs. supersingular ($h=2$) Honda formal-group carry gain (`Theorem 3`):** Divided-power exponential valuations stall at $v_p(c_{1+m(p-1)}) = 0$ at ordinary primes ($h=1$) and gain linearly at $v_p(c_{1+m(p^2-1)}) \ge m p$ at supersingular primes ($h=2$), verified live on `11a1` (`p = 7` stall `[0,0,0]` vs. `p = 2` gain `[2,5,6,9,10]`).
4. **Live PARI/GP & Arb multi-rank suite (`Proposition 4`):** Exact 2-descent proves $\mathrm{III}[2^\infty] = 0$ on `11a1, 37a1, 389a1, 5077a1, 234446a1` (ranks `0..4`) vs. $(\mathbb{Z}/2)^2$ on the quadratic-twist failing twin $y^2 = x^3 - 17^2 x$, plus quadratic-twist sign flips and outward-rounded Arb Mellin enclosures for $\Lambda_E^{(r)}(1) > 0$.

```bash
python3 -B examples/worked_run.py    # < 0.1s concrete tour
./verify_all.sh                      # full 5-stage verification gate (live PARI/GP + Arb + Lean 4)
```

---

## 2. Theorem Ledger & Standing

| Label | Result | Standing | Machine Check |
| :--- | :--- | :--- | :--- |
| `thm:bsd_homotopy` | Integral chain homotopy $dH+Hd=MI$ & Bezout support reduction | **unconditional** | Lean 4 (`homotopy_annihilates_cocycle`, `bezout_annihilator`, `smith_vs_determinant_separation`) + `B1` |
| `thm:bsd_walls` | Binary height wall (`Theorem H2`) & Kummer arbitrary-rank annihilator formula | **unconditional** | Lean 4 (`binary_height_wall`, `determinant_cone_cascade`) + `B1` |
| `thm:bsd_honda` | Honda height-1 ordinary stall vs. height-2 supersingular linear carry gain | **unconditional** | Lean 4 (`honda_height_1_vs_2_slope`) + live PARI `B4` |
| `prop:bsd_suite` | Multi-rank PARI/GP 2-descent (`0..4`), quadratic twist, formal group & Arb Mellin | **measured** | Live PARI/GP + Arb (`B2`–`B5`) |
| `thm:bsd_twist_idempotents` | Quadratic-twist parity cocycle ($w(E^d)=\chi_d(-N)w(E)$), ss invariance, & $3^k$ ramified-OFF idempotents | **unconditional** | Lean 4 (`ramified_idempotents_partition`, `supersingular_twist_invariant_vs_ordinary_flip`) + 12-twist PARI `B6` |
| `thm:bsd_ten_interrogative_eversion` | Néron–Tate Schur regulator tower ($\det H_r = \prod S_j$), $3$-state Frobenius switch, & faithful size-$2$ twist minimal packing | **unconditional** | Lean 4 (`three_state_frobenius_twist_operator`, `neron_tate_dependent_sum_det_zero`) + live PARI `B7` |
| `thm:bsd_rank_0123_closure` | Exact rank `0..3` analytic-algebraic closure bridge (`Schur` + `2`-descent + `GZK` + `Arb`) & sharp `r=4` `L''(1)=0` wall | **unconditional** | Lean 4 (`bsd_rank_0123_gzk_closure_logic`, `bsd_rank_4_gzk_wall`) + live PARI `B7` |
| `open:bsd_endpoint` | Global all-place acyclic integral comparison $j_E$ and finite-support $q_E$ at $r \ge 2$ (and $L''(1)=0$ at $r \ge 4$) | **open** | Explicitly isolated (`LTX-0` enforced) |

---

## 3. Navigation

- **Manuscript:** [`arxiv_submission/BSD_Residual.tex`](arxiv_submission/BSD_Residual.tex)
- **Reviewer Guide:** [`FOR_REVIEWERS.md`](FOR_REVIEWERS.md) · **Scene Audit:** [`SCENE.md`](SCENE.md) · **Open Frontier:** [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md)
- **Pure-`Init` Lean 4 Kernel:** [`lean/BSDKernel/HomotopyAndWalls.lean`](lean/BSDKernel/HomotopyAndWalls.lean)
- **Verifier:** [`explore/verification/verify_bsd_arithmetic_and_honda.py`](explore/verification/verify_bsd_arithmetic_and_honda.py)
