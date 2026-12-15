# Guide for Reviewers (10-Minute Audit)

## Ward 1 — Unconditional & Certified Results
1. **Pure-`Init` Lean 4 Kernel (`12` build jobs, `< 3s`, zero Mathlib, zero `sorry`, `warningAsError = true`):**
   - Inspect [`lean/BSDKernel/HomotopyAndWalls.lean`](lean/BSDKernel/HomotopyAndWalls.lean): verifies `homotopy_annihilates_cocycle`, `bezout_annihilator`, `binary_height_wall`, `determinant_cone_cascade`, `smith_vs_determinant_separation`, `honda_height_1_vs_2_slope`, and `frobenius_cycle_L2_det`.
2. **Live PARI/GP + Arb Verifier (`explore/verification/verify_bsd_arithmetic_and_honda.py`):**
   - `B1`: Smith-vs.-determinant separation (`det=4`, exponents `4` vs. `2`) + infinite-support primary failing twin.
   - `B2`: Live PARI/GP `ellrank` proving $\mathrm{III}[2^\infty] = 0$ on `11a1, 37a1, 389a1, 5077a1, 234446a1` vs. $(\mathbb{Z}/2)^2$ on $y^2 = x^3 - 17^2 x$.
   - `B3`: Live PARI/GP quadratic-twist trace flip $a_p(E^{-3}) = (-3/p)a_p(E)$ across all $p \le 47$.
   - `B4`: Live PARI/GP elliptic formal-group exponential valuations on `11a1`: ordinary $p=7$ (`[0,0,0]`) vs. supersingular $p=2$ (`[2,5,6,9,10] >= 2m`).
   - `B5`: Outward-rounded Arb Mellin quadrature certifying $\Lambda_E^{(r)}(1) > 0$ on ranks `0..3` with explicit Fourier and time tail bounds.

## Ward 2 — Three Hard Referee Questions
1. **Does this claim to solve BSD at rank $r \ge 2$?**
   **No.** `open:bsd_endpoint` is explicitly typed `open` and enforced by `LTX-0`.
2. **Why does checking finite primary parts $\mathrm{III}[\ell^\infty]$ not prove total finiteness?**
   $\bigoplus_p \mathbb{Z}/p\mathbb{Z}$ (`B1` failing twin) has every primary part finite yet infinite total group; only a global integral annihilator $M > 0$ (`Theorem 1`) bounds prime support simultaneously.
3. **What is the role of Honda formal-group height here?**
   `Theorem 3` (`B4`) connects the height-1 vs. height-2 valuation dichotomy of `relational-distinction` directly to ordinary ($p \nmid a_p$, $h=1$, zero carry gain) versus supersingular ($p \mid a_p$, $h=2$, linear rate $p/(p^2-1)$) reduction of an elliptic curve, matching the structural divide in $p$-adic Iwasawa theory without conflating local formal-group height with global Mordell–Weil rank.
