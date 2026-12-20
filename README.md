# Birch–Swinnerton-Dyer — heights, integral annihilators and rank

**Equal determinants need not give equal integral annihilators.** The matrices $\operatorname{diag}(1,4)$ and $\operatorname{diag}(2,2)$ both have determinant 4, but their cokernels have exponent 4 and 2 respectively. A regulator reading alone does not determine the integral relation. For finite-free rationally acyclic complexes an attained annihilator and [modular homology counts](SCENE.md#read-the-torsion-profile-directly-from-modular-homology) determine the entire finite integral homology profile.

This investigation develops integral comparison and height obstructions for elliptic curves, including ordinary and supersingular formal-group behavior. Exact algebraic statements and rank-specific examples (PARI/GP and Arb) are distinct from the still-open higher-rank all-place comparison required for general BSD.

[Work a small example](examples/worked_run.py) · [Paper](arxiv_submission/BSD_Residual.tex) · [Review and verification](FOR_REVIEWERS.md) · [Open statements](OPEN_STATEMENTS.md)

Verify: `./verify_all.sh` (Lean 4, live arithmetic checks, manifest, PDF and theorem ledger).

<a id="1-the-four-pillars"></a>

## 1. Results and examples

1. **Integral chain homotopy & Bezout support bound (`Theorem 1`):** Any bounded $\mathbb{Q}$-acyclic complex of finitely generated free $\mathbb{Z}$-modules admits $dH + Hd = M I$, bounding cohomology support globally to primes dividing $M$ and Bezout-combining multiple certificates to $\gcd_j M_j$. Explicit Smith-vs.-determinant twin: $\operatorname{diag}(1,4)$ vs. $\operatorname{diag}(2,2)$ share determinant `4` yet have distinct minimal annihilators `4` vs. `2`.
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

[Explore connected scenes](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#where-does-the-argument-still-have-to-cross-scales) · [Workshop map](https://github.com/TheCosmicPattern/TheCosmicPattern).
