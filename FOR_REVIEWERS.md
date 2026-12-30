# Which multiplier kills every class?

The diagonal matrices (2, 2) and (1, 4) both have determinant four. Both quotients have four elements. Doubling kills every class in the first. In the second, the last coordinate still contains an element of order four.

Try [B1 · determinant and exponent](arxiv_submission/anc/verify_bsd_arithmetic_and_honda.py). Then reverse the question in B7 below. Which change of lattice keeps the rational span but alters the determinant?

Run `python3 -B tools/check_tex_parity.py --run` to compare the manuscript companions with the reviewed [manifest](docs/governance/MANIFEST.txt) and execute each in its own directory. Install PARI/GP with its elliptic curve data and Python with `python-flint`. Use `./verify_all.sh` for the example, Lean proofs, PDF and diagram as well.

## What the checks establish

1. **Lean 4 algebraic proofs** (warnings treated as errors)
   - In [the local Lean file](lean/BSDKernel/HomotopyAndWalls.lean), `smith_block_homotopy` checks both composites on a single block. The paper supplies the decomposition. `binary_pairing_vanishes` identifies the assumption about doubling in the target. The [short example](examples/worked_run.py) changes that target. Check the hypotheses of `bsd_rank_0123_gzk_closure_logic` before applying the conclusion.
2. **Arithmetic and interval calculations**
   - [B2 · descent](arxiv_submission/anc/verify_bsd_arithmetic_and_honda.py) reads both `ellrank` bounds with the Cassels pairing entry. Their equality excludes elements of order four, so the quotient dimension gives the entire 2-primary part. It vanishes on `11a1, 37a1, 389a1, 5077a1, 234446a1`. On $y^2=x^3-17^2x$ the result is $(\mathbb Z/2)^2$. [PARI explains the three entries](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellrank).
   - [B3 · local trace](arxiv_submission/anc/verify_bsd_arithmetic_and_honda.py) checks $a_p(E^{-3})=(-3/p)a_p(E)$ for primes up to 47 other than 11. The character may vanish.
   - [B4 · formal logarithm](arxiv_submission/anc/verify_bsd_arithmetic_and_honda.py) compares the inverse series on `11a1` at 7 and 2. See the coordinate distinction below.
   - [B5 · zero count](arxiv_submission/anc/verify_bsd_arithmetic_and_honda.py) keeps the Fourier and time tails in the derivative bounds. On `234446a1` the exact central zero comes from positive algebraic rank and the rank-zero theorem. The fourth derivative and the bound on the second give a count on circles by Rouché. Try the split polynomials at the end of the paper. Which axis gives the negative reading?
   - [B6 · change the twist list](arxiv_submission/anc/verify_bsd_arithmetic_and_honda.py) and [B7](#which-lattice-does-the-determinant-measure) have ten discriminants in common. [Check the two that defeat the character test](SCENE.md#when-does-a-change-of-list-change-the-answer).

## Questions about the proofs

1. **What remains after the rank question?** Grant the [rank](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/README.md) and [finiteness](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Finiteness-of-Tate-Shafarevich-groups-of-abelian-varieties-over-number-fields-December-19-2026/README.md) statements separately. The first makes the fourth coefficient leading on `234446a1`. The second gives a finite Tate–Shafarevich group. What identifies that coefficient with the group order? The [proposed comparison](OPEN_STATEMENTS.md) must do all three jobs. This repository does not verify the external proofs. See the [Clay Mathematics Institute update](https://www.claymath.org/news/millennium-prize-problems-update-2/).
2. **Why can separate finite primary parts leave an infinite group?**
   In $\bigoplus_p \mathbb Z/p\mathbb Z$, every primary part is finite. A common positive annihilator would rule out all but finitely many of those primes.
3. **What does reduction height tell us?**
   [Lemma 2 in Relational Distinction](https://github.com/TheCosmicPattern/relational-distinction/blob/2bcc567e6435e7a74fd744fd0f095ca534e0d6b7/RH_UNIFIED_MANUSCRIPT.md#L580-L606) gives the exact valuation in the Honda coordinate. At 7, B4 on `11a1` returns three zeros. At 2, compare the height-two prediction $2m$ with $2,5,6,9,10$ at $m=1,\ldots,5$. The excesses $0,1,0,1,0$ distinguish the measured series from the model even though the lower bound holds in each test. This local height is separate from Mordell–Weil rank.

### Which lattice does the determinant measure?

On `5077a1` the triples $P,Q$ of [Theorem 6(b)](arxiv_submission/BSD_Residual.tex) have the same rational span. [B7 · point relations and regulator](arxiv_submission/anc/verify_ten_interrogative_eversion.py) checks $P=QU$ and $|\det U|=3$ by exact arithmetic. Thus $H_P=U^\top H_Q U$ and the determinant ratio is nine. It checks the third pivot numerically using the off-diagonal entries. Theorem 9 establishes saturation of $Q$ separately.

### Can the four bases and normalized values be reproduced?

1. In [B8 · basis and normalization](arxiv_submission/anc/verify_bsd_arithmetic_and_honda.py), check every nonempty binary sum against the duplication equation at a prime no larger than 17. Full rational span also uses the B2 upper rank bounds. For the primitive height inequality check non-lifting at each odd bad prime and the factor at two on the last curve.
2. Keep the fractional parts $r_i$ of all lattice coordinates. Give the lower and upper adjacent integers weights $1-r_i,r_i$ and take the product weights on the corners. The mean error in each coordinate is zero, so the mixed terms cancel in the weighted height. Its mean is $\sum_i r_i(1-r_i)\widehat h(Q_i)$, at most $\sum_i\widehat h(Q_i)/4$. Some representative is therefore within the search bound. B8 checks all coprime numerators and positive denominators in the box, including nonsquare denominators. The counts up to negation are 3, 3, 3 and 21. Every point returns by exact addition with coefficients between $-3$ and $3$.
3. Compare the height enclosures after 8 and 180 duplications. B8 checks a fresh [PARI determinant](https://pari.math.u-bordeaux.fr/dochtml/html/Elliptic_curves.html#ellheightmatrix) on the original points. The interval proof uses the duplication calculation, both real components of the minimal differential and the completed derivative divided by its factorial. Run `python3 -B arxiv_submission/anc/verify_bsd_arithmetic_and_honda.py --balls` for each midpoint and radius as integer multiples of powers of two. An interval containing zero still permits a nonzero result.
4. Lean checks the strict rational gap after clearing denominators. A denominator bound for the actual leading term needs an identification with arithmetic data. Two comparisons of the same number could bound its denominator by a greatest common divisor even if neither bound is small.
5. Keep all reductions of each rational point together. Compare the translates of the doubles with the labels in the table. Delete each of the four places in turn, then change from doubles to triples at 313. The kernel assertion uses the already established index.
6. In the simultaneous comparison test, apply every integral row operation to both matrices. Check the zero rows before concluding anything about $C_2$ and $C_4-1$. The example supplies no arithmetic identification.

## Errata

None logged on initial release (2026-12-14).

## Local revision after initial release

The former B5 run stopped at conductor 5077. On 234446 the fourth derivative now has two enclosures. The second derivative enclosure still contains zero. These bounds leave the order undecided on their own. The argument counting zeros uses exact central vanishing from arithmetic. B2 explains why equal rank bounds determine the whole 2-primary part. B3 includes primes 2 and 3, and B4 checks the displayed traces and individual valuations.

B7 distinguishes sublattice index three from height determinant ratio nine. The twist labels for trace at seven, character at seven and splitting type give the same partition. B6 and B7 each use twelve discriminants with ten shared.

B8 now certifies saturation of the four proposed bases by finite height searches. The index-three comparison in B7 alone gave a relative index. A second index-three list occurs at rank four. B5 now uses 22,000 coefficients at conductor 234446 and degree 399, tightening the earlier $10^{-36}$ radius to $10^{-51}$. Neither radius establishes exact coincidence.

## Questions and verification reports

The project opened [the higher-rank comparison question](https://github.com/TheCosmicPattern/bsd/issues/1). Add evidence about that question to its thread. When reporting a numerical discrepancy, include the curve, the quantity calculated, its normalization, the revision and the command. For an enclosure, include its endpoints so that someone else can compare the same quantity at the same precision. [Report a verification discrepancy or a proof objection.](https://github.com/TheCosmicPattern/bsd/issues/new/choose)
