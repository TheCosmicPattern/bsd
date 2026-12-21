# Birch–Swinnerton-Dyer — Integral Annihilators, Rank-4 Bases & Formal-Group Valuations

**On rank-4 elliptic curve `234446a1`, four zeros of the completed $L$-function lie within `10⁻⁵¹` of the center, an index-3 sublattice conceals a `9×` regulator trap, and the proved full integral Mordell–Weil basis matches the normalized fourth $L$-derivative to `10⁻¹⁰⁰`.** This repository combines a pure-`Init` Lean 4 kernel, live PARI/GP 2-descent, outward-rounded Arb Mellin enclosures, and an `amsart` manuscript studying integral chain homotopies, binary height walls, and ordinary-vs.-supersingular Honda valuations — while keeping all-place higher-rank BSD comparison explicitly isolated in [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md).

## Headline Findings

Every result below is checked live by Lean 4, PARI/GP, and Arb (`./verify_all.sh`); higher-rank all-place BSD comparison and whether $L''(1) = 0$ on `234446a1` remain explicitly open.

| Finding | Bottom-Line Result | Verification | Source |
|---|---|---|---|
| **Rank-4 Integral Basis & `10⁻¹⁰⁰` Match (`Thm 9`)** | Proves `(4,3), (5,-2), (6,-1), (8,7)` generate the full Mordell–Weil group of **`234446a1`**, exposing an index-3 sublattice that distorts the regulator by **`9×`**, and matching the normalized 4th $L$-derivative to **`10⁻¹⁰⁰`** (with an exact denominator-bound test for whether all 4 zeros coincide). | Lean 4 (`normalized_coefficient_gap`) + PARI/GP `B8` | [`arxiv_submission/BSD_Residual.tex`](arxiv_submission/BSD_Residual.tex#L285) · [`examples/worked_run.py`](examples/worked_run.py) |
| **Four Zeros Within `10⁻⁵¹` & Two-Axis Test (`Thm 8`)** | Encloses four zeros of $\Lambda_E(1+z)$ on `234446a1` within **`10⁻⁵¹`** of the center (none out to `10⁻²`) and gives a contour moment $J$ + two-axis sign criterion $F(x)F(ix) < 0$ separating split pairs from coinciding zeros. | Arb ball enclosures `B5` + analytic proof | [`arxiv_submission/BSD_Residual.tex`](arxiv_submission/BSD_Residual.tex#L160) |
| **Determinant Blindness & Binary Height Wall (`Thm 1–2`)** | $\operatorname{diag}(1,4)$ and $\operatorname{diag}(2,2)$ share determinant `4` yet have distinct minimal integral annihilators `4` vs. `2`; every real bilinear pairing vanishes identically on exponent-2 torsion (`Theorem H2`), while any global annihilator $M$ recovers $\lvert\mathrm{III}(E)\rvert$ at arbitrary rank $r$. | Lean 4 (`smith_vs_determinant_separation`, `binary_height_wall`) + `B1` | [`SCENE.md`](SCENE.md#read-the-torsion-profile-directly-from-modular-homology) · [`lean/BSDKernel/HomotopyAndWalls.lean`](lean/BSDKernel/HomotopyAndWalls.lean) |
| **Ordinary Stall vs. Supersingular Gain (`Thm 3`)** | Honda formal-group divided-power valuations stall at `0` at ordinary primes ($h=1$) and grow linearly ($\ge mp$) at supersingular primes ($h=2$) — verified live on `11a1` (`p = 7`: `[0,0,0]` vs. `p = 2`: `[2,5,6,9,10]`). | Lean 4 (`honda_height_1_vs_2_slope`) + live PARI `B4` | [`explore/verification/verify_bsd_arithmetic_and_honda.py`](explore/verification/verify_bsd_arithmetic_and_honda.py) |
| **Multi-Rank 2-Descent & `r = 4` Wall (`Thm 7, Prop 4`)** | Exact 2-descent verifies $\mathrm{III}[2^\infty] = 0$ across ranks `0..4` (`11a1, 37a1, 389a1, 5077a1, 234446a1`) vs. $(\mathbb{Z}/2)^2$ on the quadratic-twist twin $y^2 = x^3 - 17^2x$, closing ranks `0..3` via GZK/parity/Schur and pinning the sharp $r=4$ `L''(1)=0` wall. | Lean 4 (`bsd_rank_0123_gzk_closure_logic`, `bsd_rank_4_gzk_wall`) + PARI `B2–B7` | [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) · [`FOR_REVIEWERS.md`](FOR_REVIEWERS.md) |

**Equal determinants need not give equal integral annihilators.** The matrices $\operatorname{diag}(1,4)$ and $\operatorname{diag}(2,2)$ both have determinant 4, but their cokernels have exponent 4 and 2 respectively. A regulator reading alone does not determine the integral relation. For finite-free rationally acyclic complexes an attained annihilator and [modular homology counts](SCENE.md#read-the-torsion-profile-directly-from-modular-homology) determine the entire finite integral homology profile.
**Four zeros of the completed $L$-function of $\texttt{234446a1}$ lie within $10^{-51}$ of the center, counted with multiplicity.** There are no others out to $10^{-2}$. The rational point group has rank four. Do all four zeros coincide?

This investigation develops integral comparison and height obstructions for elliptic curves, including ordinary and supersingular formal-group behavior. Exact algebraic statements and rank-specific examples (PARI/GP and Arb) are distinct from the still-open higher-rank all-place comparison required for general BSD.
[Theorem 8](arxiv_submission/BSD_Residual.tex#L160) gives two ways to tell. The contour moment $J$ returns twice the signed square of the displacement. If a pair splits, $F(x)F(ix)$ turns negative exactly inside its radius, where $F(z)=\Lambda_E(1+z)$. A finite interval containing zero for $F''(0)$ leaves both ranks two and four possible.

[Theorem 9](arxiv_submission/BSD_Residual.tex#L285) proves that $(4,3),(5,-2),(6,-1),(8,7)$ generate the full rational point group of this curve. A second list of four independent points misses two of the three cosets. Using its determinant would divide the normalized coefficient by nine. With the full regulator the normalized fourth coefficient lies within $10^{-100}$ of one.

At [four good primes](arxiv_submission/BSD_Residual.tex#L370), every proper selection of the local parity readings admits every tuple. Together they admit 16 of 32. Even all parity readings miss the index-three defect. Reduction modulo triples at 313 distinguishes all three cosets.

There is an exact test. If the **first nonzero** normalized coefficient is rational with denominator at most $10^{100}$, the four zeros coincide and that coefficient equals one. If the central order is two, its normalized coefficient has absolute value strictly between zero and $10^{-100}$. Establishing the arithmetic premise remains open.

Modularity and Gross–Zagier–Kolyvagin give rank equality and finiteness of the Tate–Shafarevich group at analytic rank at most one. For the first four benchmarks, descent, parity and derivative bounds give rank equality through rank three. The full higher-rank comparison must also recover the leading coefficient. It must account for Frobenius weights, quadratic-twist trace flips, the prime powers lost in a determinant and the vanishing of real pairings on binary torsion.

Run `./verify_all.sh` with Python 3, python-flint, PARI/GP, the Lean toolchain in lean/lean-toolchain and Tectonic. B5 checks the analytic bounds and three possible zero configurations. B8 checks the four bases, real periods, regulators and coefficient ratios. The manuscript supplies the complex analysis.

[Work a small example](examples/worked_run.py) · [Paper](arxiv_submission/BSD_Residual.tex) · [Review, corrections and reports](FOR_REVIEWERS.md) · [Open statements](OPEN_STATEMENTS.md)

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
| `thm:bsd_cluster` | Four zeros at conductor 234446, contour moment and two-axis sign test | **unconditional** | B5 enclosures, analytic proof in manuscript |
| `thm:bsd_bases` | Full integral bases at ranks one through four and the normalized coefficient test | **unconditional** | B8, manuscript and Lean `normalized_coefficient_gap` |
| `open:bsd_endpoint` | Global all-place acyclic integral comparison $j_E$ and finite-support $q_E$ at $r \ge 2$ (including the question of $L''(1)=0$ for 234446a1) | **open** | Explicitly isolated (`LTX-0` enforced) |

---

## 3. Navigation

- **Manuscript:** [`arxiv_submission/BSD_Residual.tex`](arxiv_submission/BSD_Residual.tex)
- **Reviewer Guide:** [`FOR_REVIEWERS.md`](FOR_REVIEWERS.md) · **Scene Audit:** [`SCENE.md`](SCENE.md) · **Open Frontier:** [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md)
- **Pure-`Init` Lean 4 Kernel:** [`lean/BSDKernel/HomotopyAndWalls.lean`](lean/BSDKernel/HomotopyAndWalls.lean)
- **Verifier:** [`explore/verification/verify_bsd_arithmetic_and_honda.py`](explore/verification/verify_bsd_arithmetic_and_honda.py)

[Explore connected scenes](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#where-does-the-argument-still-have-to-cross-scales) · [Workshop map](https://github.com/TheCosmicPattern/TheCosmicPattern).

### Which lattice does the determinant measure?

On `5077a1` the triples $P,Q$ in [Theorem 6(b)](arxiv_submission/BSD_Residual.tex) have the same rational span. B7 checks the point equations $P=QU$ exactly and $|\det U|=3$. The height determinants differ by a factor of nine. B8 proves saturation separately. Every coset has a representative with rational $x=a/b$ in lowest terms and $\max(|a|,b)\le1$, or the identity. All three affine pairs up to negation are recovered in the proposed basis. At conductor 234446 the corresponding bound is 26 and all 21 pairs are recovered. B7 now computes the third pivot from the off-diagonal entries. Its numerical check is separate from the exact point relations.
