# Review: results, questions and evidence

## Ward 1 — Unconditional & Certified Results
1. **Pure-`Init` Lean 4 Kernel (`12` build jobs, `< 3s`, zero Mathlib, zero `sorry`, `warningAsError = true`):**
   - Inspect [`lean/BSDKernel/HomotopyAndWalls.lean`](lean/BSDKernel/HomotopyAndWalls.lean): verifies `homotopy_annihilates_cocycle`, `bezout_annihilator`, `binary_height_wall`, `determinant_cone_cascade`, `smith_vs_determinant_separation`, `honda_height_1_vs_2_slope`, and `frobenius_cycle_L2_det`.
2. **Live PARI/GP + Arb Verifier (`explore/verification/verify_bsd_arithmetic_and_honda.py`):**
   - `B1`: Smith-vs.-determinant separation (`det=4`, exponents `4` vs. `2`) + infinite-support primary failing twin.
   - `B2`: Live PARI/GP `ellrank` proving $\mathrm{III}[2^\infty] = 0$ on `11a1, 37a1, 389a1, 5077a1, 234446a1` vs. $(\mathbb{Z}/2)^2$ on $y^2 = x^3 - 17^2 x$.
   - `B3`: Live PARI/GP quadratic-twist trace flip $a_p(E^{-3}) = (-3/p)a_p(E)$ across all $p \le 47$.
   - `B4`: Live PARI/GP elliptic formal-group exponential valuations on `11a1`: ordinary $p=7$ (`[0,0,0]`) vs. supersingular $p=2$ (`[2,5,6,9,10] >= 2m`).
   - `B5`: Outward-rounded Arb Mellin quadrature certifying $\Lambda_E^{(r)}(1) > 0$ through algebraic rank four with explicit Fourier and time tail bounds.
   - For 234446a1, check the two root counts separately. The exact central zero follows from positive algebraic rank and the rank-zero theorem. The fourth derivative and the bound on the second give the count on circles by Rouché. Try the two split polynomials at the end of the proof. Both meet the printed margins. Check that the sign of the negative factor selects the axis.
   - In B2 read both rank bounds with the Cassels pairing entry. Their equality excludes order four, so the quotient dimension recovers the full 2-primary group. See the [PARI technical explanation](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellrank).

## Ward 2 — Three Hard Referee Questions
1. **Does this claim to solve BSD at rank $r \ge 2$?**
   **No.** `open:bsd_endpoint` is explicitly typed `open` and enforced by `LTX-0`.
2. **Why does checking finite primary parts $\mathrm{III}[\ell^\infty]$ not prove total finiteness?**
   $\bigoplus_p \mathbb{Z}/p\mathbb{Z}$ (`B1` failing twin) has every primary part finite yet infinite total group; only a global integral annihilator $M > 0$ (`Theorem 1`) bounds prime support simultaneously.
3. **What is the role of Honda formal-group height here?**
   `Theorem 3` (`B4`) connects the height-1 vs. height-2 valuation dichotomy of `relational-distinction` directly to ordinary ($p \nmid a_p$, $h=1$, zero carry gain) versus supersingular ($p \mid a_p$, $h=2$, linear rate $p/(p^2-1)$) reduction of an elliptic curve, matching the structural divide in $p$-adic Iwasawa theory without conflating local formal-group height with global Mordell–Weil rank.

### Which lattice does the determinant measure?

On `5077a1` the triples $P,Q$ in [Theorem 6(b)](arxiv_submission/BSD_Residual.tex) have the same rational span. B7 checks the point equations $P=QU$ exactly and $|\det U|=3$. The height determinants differ by a factor of nine. The separate saturation proof is in Theorem 9. B7 now computes the third pivot from the off-diagonal entries. Its numerical check is separate from the exact point relations.

### Can the four bases and normalized values be reproduced?

1. In [B8](explore/verification/verify_bsd_arithmetic_and_honda.py#L216), check every nonempty binary sum against the duplication equation at a prime no larger than 17. Full rational span also uses the B2 upper rank bounds. For the primitive height inequality, check non-lifting at each odd bad prime and the factor at two on the last curve.
2. Apply independent unbiased rounding to the proposed lattice coordinates. It bounds one representative in each coset. B8 searches every coprime numerator and positive denominator within the bound, including nonsquare denominators. The counts up to negation are 3, 3, 3 and 21. Each point returns by exact addition with coefficients between $-3$ and $3$.
3. For the real factors compare the enclosures after 8 and 180 duplications. Integrate both real components of the minimal differential. Use the [PARI height normalization](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellheightmatrix) consistently. The Mellin calculation divides the completed derivative by the factorial. At conductor 234446 it is the fourth coefficient whose ratio is near one. The second could still be nonzero.
4. Lean checks the strict rational gap after clearing denominators. A denominator bound for the actual leading term needs an identification with arithmetic data. Two comparisons of the same number could bound its denominator by a greatest common divisor even if neither bound is small.
5. Keep all reductions of each rational point together. Compare the translates of the doubles with the labels in the table. Delete each of the four places in turn, then change from doubles to triples at 313. The kernel assertion uses the already established index.
6. In the simultaneous comparison test, apply every integral row operation to both matrices. Check the zero rows before concluding anything about $C_2$ and $C_4-1$. The example supplies no arithmetic identification.

## Errata

None logged on initial release (2026-12-14).

## Local revision after initial release

The former B5 run stopped at conductor 5077. The fourth derivative at 234446 now has two enclosures, with a separate bound on the second. The argument counting four zeros uses exact central vanishing from arithmetic. Rank four remains undecided analytically. B2 now spells out why equal rank bounds determine the whole 2-primary part. B3 includes primes 2 and 3, and B4 checks the displayed traces and individual valuations.

B7 distinguishes sublattice index three from height determinant ratio nine. The twist labels for trace at seven, character at seven and splitting type give the same partition. B6 and B7 each use twelve discriminants with ten shared.

B8 now certifies saturation of the four proposed bases by finite height searches. The index-three comparison in B7 alone gave a relative index. A second index-three list occurs at rank four. B5 now uses 22,000 coefficients at conductor 234446 and degree 399, tightening the earlier $10^{-36}$ radius to $10^{-51}$. Neither radius establishes exact coincidence.

## Questions and verification reports

The project opened [the higher-rank comparison question](https://github.com/TheCosmicPattern/bsd/issues/1). Add evidence about that question to its thread. When reporting a numerical discrepancy, include the curve, the quantity calculated, its normalization, the revision and the command. For an enclosure, include its endpoints so that someone else can compare the same quantity at the same precision. [Report a verification discrepancy or a proof objection.](https://github.com/TheCosmicPattern/bsd/issues/new/choose)
