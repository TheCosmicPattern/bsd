# Birch–Swinnerton-Dyer — Integral Annihilators, Rank-4 Bases & Formal-Group Valuations

> **Navigation:** [`TheCosmicPattern`](https://github.com/TheCosmicPattern/TheCosmicPattern) › [Scene Atlas: Crossing scales](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#where-does-the-argument-still-have-to-cross-scales) › **`bsd`** · [`SCENE.md`](SCENE.md) · [Worked Example](examples/worked_run.py) · [Open Statements](OPEN_STATEMENTS.md) · Peers: [`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction) · [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals) · [`hodge`](https://github.com/TheCosmicPattern/hodge)

**Equal determinants need not give equal integral annihilators ($\mathrm{diag}(1,4)$ vs. $\mathrm{diag}(2,2)$), and four zeros of the completed $L$-function of rank-4 `234446a1` lie within `10⁻⁵¹` of the center.** This investigation pairs a pure-`Init` Lean 4 kernel, live PARI/GP 2-descent, outward-rounded Arb Mellin enclosures, and an `amsart` manuscript to study integral chain homotopies, formal-group valuations, and full Mordell–Weil lattice saturation — keeping general all-place higher-rank BSD comparison and whether $L''(1) = 0$ on `234446a1` explicitly isolated in [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md).

---

## Outstanding Findings

Every result below is verified live by Lean 4, PARI/GP, and Arb (`./verify_all.sh`); higher-rank all-place BSD comparison and whether $L''(1) = 0$ on `234446a1` remain explicitly open:

| Finding | Bottom-Line Verified Result | Verification | Source |
|---|---|---|---|
| **Rank-4 Integral Basis & `10⁻¹⁰⁰` Match (`Thm 9`)** | Proves `(4,3), (5,-2), (6,-1), (8,7)` generate the full Mordell–Weil group of **`234446a1`**, exposing an index-3 sublattice that distorts the regulator by **`9×`**, and matching the normalized 4th $L$-derivative to **`10⁻¹⁰⁰`** (with an exact denominator-bound test for whether all 4 zeros coincide). | Lean 4 (`normalized_coefficient_gap`) + PARI/GP `B8` | [`arxiv_submission/BSD_Residual.tex`](arxiv_submission/BSD_Residual.tex#L285) · [`examples/worked_run.py`](examples/worked_run.py) |
| **Four Zeros Within `10⁻⁵¹` & Two-Axis Test (`Thm 8`)** | Encloses four zeros of $\Lambda_E(1+z)$ on `234446a1` within **`10⁻⁵¹`** of the center (none out to `10⁻²`) and gives a contour moment $J$ + two-axis sign criterion $F(x)F(ix) < 0$ separating split pairs from coinciding zeros. | Arb ball enclosures `B5` + analytic proof | [`arxiv_submission/BSD_Residual.tex`](arxiv_submission/BSD_Residual.tex#L160) |
<<<<<<< Updated upstream
| **Determinant Blindness & Binary Height Wall (`Thm 1–2`)** | $\operatorname{diag}(1,4)$ and $\operatorname{diag}(2,2)$ share determinant `4` yet have distinct minimal integral annihilators `4` vs. `2` (`modular_homology_torsion_profile_exact`); every real bilinear pairing vanishes identically on exponent-2 torsion (`Theorem H2`), while any global annihilator $M$ recovers $\lvert\mathrm{III}(E)\rvert$ at arbitrary rank $r$. | Lean 4 (`smith_vs_determinant_separation`, `modular_homology_torsion_profile_exact`, `binary_height_wall`) + `B1` | [`SCENE.md`](SCENE.md#read-the-torsion-profile-directly-from-modular-homology) · [`lean/BSDKernel/HomotopyAndWalls.lean`](lean/BSDKernel/HomotopyAndWalls.lean) |
=======
| **Determinant Blindness & Binary Height Wall (`Thm 1–2`)** | $\mathrm{diag}(1,4)$ and $\mathrm{diag}(2,2)$ share determinant `4` yet have distinct minimal integral annihilators `4` vs. `2`; every real bilinear pairing vanishes identically on exponent-2 torsion (`Theorem H2`), while any global annihilator $M$ recovers $\lvert\mathrm{III}(E)\rvert$ at arbitrary rank $r$. | Lean 4 (`smith_vs_determinant_separation`, `binary_height_wall`) + `B1` | [`SCENE.md`](SCENE.md#read-the-torsion-profile-directly-from-modular-homology) · [`lean/BSDKernel/HomotopyAndWalls.lean`](lean/BSDKernel/HomotopyAndWalls.lean) |
>>>>>>> Stashed changes
| **Ordinary Stall vs. Supersingular Gain (`Thm 3`)** | Honda formal-group divided-power valuations stall at `0` at ordinary primes ($h=1$) and grow linearly ($\ge mp$) at supersingular primes ($h=2$) — verified live on `11a1` (`p = 7`: `[0,0,0]` vs. `p = 2`: `[2,5,6,9,10]`). | Lean 4 (`honda_height_1_vs_2_slope`) + live PARI `B4` | [`explore/verification/verify_bsd_arithmetic_and_honda.py`](explore/verification/verify_bsd_arithmetic_and_honda.py) |
| **Multi-Rank 2-Descent & `r = 4` Wall (`Thm 7, Prop 4`)** | Exact 2-descent verifies $\mathrm{III}[2^\infty] = 0$ across ranks `0..4` (`11a1, 37a1, 389a1, 5077a1, 234446a1`) vs. $(\mathbb{Z}/2)^2$ on the quadratic-twist twin $y^2 = x^3 - 17^2x$, closing ranks `0..3` via GZK/parity/Schur (`bsd_rank_parity_general_closure`) and pinning the sharp $r=4$ `L''(1)=0` wall. | Lean 4 (`bsd_rank_0123_gzk_closure_logic`, `bsd_rank_parity_general_closure`, `bsd_rank_4_gzk_wall`) + PARI `B2–B7` | [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) · [`FOR_REVIEWERS.md`](FOR_REVIEWERS.md) |

```bash
python3 -B examples/worked_run.py    # < 0.1s concrete tour
./verify_all.sh                      # Lean 4, live PARI/GP (B2–B8), Arb (B5), manifest, PDF & DAG
```

*(Requires Python 3, `python-flint`, PARI/GP, the Lean toolchain in `lean/lean-toolchain`, and Tectonic for the full build.)*

[Work a small example](examples/worked_run.py) · [Paper](arxiv_submission/BSD_Residual.tex) · [Review, corrections and reports](FOR_REVIEWERS.md) · [Open statements](OPEN_STATEMENTS.md)

---

<a id="1-the-four-pillars"></a>

## 1. Formal-Group Mechanics & Rank-4 Case Study

### A. Integral Homotopies, Heights & Formal-Group Carries (`Theorems 1–3, Proposition 4`)

1. **Integral chain homotopy & Bezout support (`Theorem 1`):** Any bounded $\mathbb{Q}$-acyclic complex of finitely generated free $\mathbb{Z}$-modules admits $dH + Hd = MI$, bounding cohomology support globally to primes dividing $M$ and Bezout-combining multiple certificates to $\gcd_j M_j$. An attained annihilator together with [modular homology counts](SCENE.md#read-the-torsion-profile-directly-from-modular-homology) determines the full finite integral homology profile (generalizing the exact Smith Normal Form checks in [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals)).
2. **Binary height wall & arbitrary-rank Kummer formula (`Theorem 2`):** Because every real bilinear pairing vanishes on exponent-2 torsion, real Néron–Tate heights cannot factor through $E[2]$; conversely, any global annihilator $M$ of $\mathrm{III}(E/\mathbb{Q})$ yields $|\mathrm{III}(E)| = |\mathrm{Sel}_M(E)|/(M^r |E(\mathbb{Q})[M]|)$ at arbitrary rank $r$.
3. **Honda height-$1$ vs. height-$2$ carry law (`Theorem 3`):** Directly instantiating `Lemma 2` of [`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction), divided-power valuations stay flat ($v_p(c_{1+m(p-1)}) = 0$) at ordinary primes and grow linearly ($v_p(c_{1+m(p^2-1)}) \ge mp$) at supersingular primes.
4. **Descent, GZK & higher-rank gap (`Proposition 4`, `Theorem 7`):** Modularity and Gross–Zagier–Kolyvagin settle rank equality and finiteness of $\mathrm{III}$ at analytic rank $\le 1$; descent, parity, and outward-rounded Arb bounds extend rank equality through rank `3` on the benchmark curves. Full higher-rank BSD still requires recovering the leading coefficient across Frobenius weights, quadratic-twist flips, prime powers lost in determinants, and binary torsion.

### B. Rank-4 Case Study (`234446a1`) & Lattice Saturation (`Theorems 6(b), 8, 9`)

- **Do all four zeros coincide? (`Theorem 8`, `B5`):** Writing $F(z) = \Lambda_E(1+z)$, the contour moment $J$ equals twice the signed square of displacement; if a pair splits, $F(x)F(ix) < 0$ inside its radius, whereas a finite interval around zero for $F''(0)$ leaves both ranks `2` and `4` open. **Exact arithmetic criterion (`Theorem 9`):** if the *first nonzero* normalized coefficient is rational with denominator $\le 10^{100}$, all four zeros coincide and that coefficient equals `1`; if the central order is `2`, its normalized coefficient lies strictly in $(0, 10^{-100})$. Establishing that arithmetic premise remains open.
- **Why local parity misses an index-3 sublattice (`Theorem 9`):** At [four good primes](arxiv_submission/BSD_Residual.tex#L370), every proper subset of parity readings admits every tuple and all four together admit `16` of `32` — yet even all parity readings miss the index-3 coset defect on `234446a1`. Reduction modulo triples at **`313`** cleanly distinguishes all three cosets.
- **Which lattice does the determinant measure? (`Theorem 6(b)`, `B7–B8`):** On `5077a1`, the triples $P, Q$ span the same rational lattice with $P = QU$ and $|\det U| = 3$, shifting height determinants by a factor of `9`. `B8` proves saturation separately: on `5077a1`, every coset has a representative with $x = a/b$ ($\max(|a|, b) \le 1$) or the identity, recovering all `3` affine pairs up to negation; on `234446a1`, the corresponding bound is `26` and all `21` pairs are recovered. (`B7` computes the third pivot from off-diagonal entries separately from exact point relations.)

---

## 2. Theorem Ledger & Standing

| Label | Result | Standing | Machine Check |
| :--- | :--- | :--- | :--- |
| `thm:bsd_homotopy` | Integral chain homotopy $dH+Hd=MI$, Bezout support reduction, & exact modular-homology torsion profile | **unconditional** | Lean 4 (`homotopy_annihilates_cocycle`, `bezout_annihilator`, `smith_vs_determinant_separation`, `modular_homology_torsion_profile_exact`) + `B1` |
| `thm:bsd_walls` | Binary height wall (`Theorem H2`) & Kummer arbitrary-rank annihilator formula | **unconditional** | Lean 4 (`binary_height_wall`, `determinant_cone_cascade`) + `B1` |
| `thm:bsd_honda` | Honda height-1 ordinary stall vs. height-2 supersingular linear carry gain | **unconditional** | Lean 4 (`honda_height_1_vs_2_slope`) + live PARI `B4` |
| `prop:bsd_suite` | Multi-rank PARI/GP 2-descent (`0..4`), quadratic twist, formal group & Arb Mellin | **measured** | Live PARI/GP + Arb (`B2`–`B5`) |
| `thm:bsd_twist_idempotents` | Quadratic-twist parity cocycle ($w(E^d)=\chi_d(-N)w(E)$), ss invariance, & $3^k$ ramified-OFF idempotents | **unconditional** | Lean 4 (`ramified_idempotents_partition`, `supersingular_twist_invariant_vs_ordinary_flip`) + 12-twist PARI `B6` |
| `thm:bsd_ten_interrogative_eversion` | Néron–Tate Schur regulator tower ($\det H_r = \prod S_j$), $3$-state Frobenius switch, & faithful size-$2$ twist minimal packing | **unconditional** | Lean 4 (`three_state_frobenius_twist_operator`, `neron_tate_dependent_sum_det_zero`) + live PARI `B7` |
| `thm:bsd_rank_0123_closure` | Exact rank `0..3` analytic-algebraic closure bridge (`Schur` + `2`-descent + `GZK` + `Arb`), generalized rank-parity closure, & sharp `r=4` `L''(1)=0` wall | **unconditional** | Lean 4 (`bsd_rank_0123_gzk_closure_logic`, `bsd_rank_parity_general_closure`, `bsd_rank_4_gzk_wall`) + live PARI `B7` |
| `thm:bsd_cluster` | Four zeros at conductor 234446, contour moment and two-axis sign test | **unconditional** | B5 enclosures, analytic proof in manuscript |
| `thm:bsd_bases` | Full integral bases at ranks one through four and the normalized coefficient test | **unconditional** | B8, manuscript and Lean `normalized_coefficient_gap` |
| `open:bsd_endpoint` | Global all-place acyclic integral comparison $j_E$ and finite-support $q_E$ at $r \ge 2$ (including the question of $L''(1)=0$ for 234446a1) | **open** | Explicitly isolated (`LTX-0` enforced) |

---

## 3. Navigation & Peer Repositories

- **Manuscript & Review:** [`arxiv_submission/BSD_Residual.tex`](arxiv_submission/BSD_Residual.tex) · [`FOR_REVIEWERS.md`](FOR_REVIEWERS.md) · [`SCENE.md`](SCENE.md) · [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md)
- **Lean 4 & Verifier:** [`lean/BSDKernel/HomotopyAndWalls.lean`](lean/BSDKernel/HomotopyAndWalls.lean) · [`verify_bsd_arithmetic_and_honda.py`](explore/verification/verify_bsd_arithmetic_and_honda.py)
- **Peers across [`TheCosmicPattern`](https://github.com/TheCosmicPattern):** Shares height-$h$ Honda valuations (`Lemma 2`) and the `190`-theorem bare-`Init` Lean 4 core (pinned via [`lean/lakefile.toml`](lean/lakefile.toml) and verified in [`lean/Main.lean`](lean/Main.lean), including `abelian_order_census_xor_mod4_trichotomy` and `composite_readout_complement_kernel_identity` — the shared evaluation-order principle where taking determinants or real pairings before prime-power annihilators erases torsion structure just as reducing composite readouts without the terminal kernel $K_N$ erases the exact complement shift — [`JointReciprocity.lean`](https://github.com/TheCosmicPattern/relational-distinction/blob/main/lean/ResidualObstruction/JointReciprocity.lean), [Precipitated Offset Differential Relations](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#precipitated-offset-differential-relations-across-the-seven-kernels)) with [`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction), integral Smith Normal Form with [`exact-residuals`](https://github.com/TheCosmicPattern/exact-residuals), and modular-homology torsion profiles with [`hodge`](https://github.com/TheCosmicPattern/hodge).

[Explore connected scenes](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#where-does-the-argument-still-have-to-cross-scales) · [Workshop Root (`TheCosmicPattern`)](https://github.com/TheCosmicPattern/TheCosmicPattern)
