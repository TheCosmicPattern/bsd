# Birch and Swinnerton-Dyer at the central point

[Paper and claim map](https://thecosmicpattern.github.io/bsd/) · [Review guide](FOR_REVIEWERS.md) · [Worked example](examples/worked_run.py) · [Open problem](OPEN_STATEMENTS.md) · [Workshop atlas](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#where-does-the-argument-still-have-to-cross-scales)

**Four zeros lie within $10^{-51}$ of the center. Do they coincide?** On the curve `234446a1` the answer separates analytic rank four from analytic rank two. The [proof](arxiv_submission/BSD_Residual.tex) counts the zeros with multiplicity. The following test explains what is still missing.

<a id="outstanding-findings"></a>
<a id="1-the-four-pillars"></a>
<a id="1-formal-group-mechanics--rank-4-case-study"></a>
<a id="b-rank-4-case-study-234446a1--lattice-saturation-theorems-6b-8-9"></a>

## Try both axes

Take $F(z)=(68923/100)z^4+a z^2$. Try $a=0$, then $a=\pm10^{-101}$. These are controls with the same coefficient bounds as the proof. At $x^2=10^{-102}$ the product $F(x)F(ix)$ is positive in all three cases. Now use $x^2=10^{-106}$.

| What becomes negative? | Where are the two additional zeros? |
|---|---|
| $F(x)$ | On the real axis |
| $F(ix)$ | On the imaginary axis |
| Neither | At zero in this three-case experiment |

Within the range in [Theorem 8](https://thecosmicpattern.github.io/bsd/#thm:bsd_cluster), one negative product would settle splitting for the curve. A positive result at one radius can miss a closer pair.

**What if we already have rank equality?** Taking the [December 19 rank statement](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/README.md) as an additional premise, all four zeros coincide. The product is then positive throughout $0<x\le1/100$. The calculation below asks what this tells us about the value of the leading coefficient. The [review guide](FOR_REVIEWERS.md#questions-about-the-proofs) distinguishes the two claims.

<a id="a-integral-homotopies-heights--formal-group-carries-theorems-13-proposition-4"></a>

## Which lattice supplied the number?

On the same curve the points $(4,3),(5,-2),(6,-1),(8,7)$ form an integral basis. An alternative list spans the same rational space and has index three. Using it multiplies the height determinant by nine. Every reduction modulo doubles misses the difference. At the prime 313 the class modulo triples identifies the missing cosets. [Compare the tests](SCENE.md) and [reproduce the normalization](FOR_REVIEWERS.md#can-the-four-bases-and-normalized-values-be-reproduced).

The completed fourth coefficient, normalized with the full regulator, lies within $10^{-100}$ of one. The BSD formula needs the **first nonzero** coefficient. If that coefficient in this normalization is rational with reduced denominator at most $10^{100}$, [Theorem 9](https://thecosmicpattern.github.io/bsd/#thm:bsd_bases) forces both coincidence and value one. The arithmetic premise remains open.

<a id="2-theorem-ledger--standing"></a>

## Try the checks

```sh
python3 -B examples/worked_run.py
python3 -B tools/check_tex_parity.py --run
./verify_all.sh
```

The first uses standard Python. The [two companion programs](FOR_REVIEWERS.md#what-the-checks-establish) also need PARI/GP with elliptic curve data and Python with `python-flint`. The full build uses [Lean](lean/Main.lean) with a [pinned library](lean/lakefile.toml) and Tectonic. Open `_site/index.html` locally or [choose a claim online](https://thecosmicpattern.github.io/bsd/#claims). Check the resulting links with Poppler and `python3 -B tools/check_tex_parity.py --site`.

[The Lean file](lean/BSDKernel/HomotopyAndWalls.lean) checks algebraic implications. The [paper](arxiv_submission/BSD_Residual.tex) and the [calculations](FOR_REVIEWERS.md) supply different parts of the argument, including descent, the Honda coordinate, twists, heights and Mellin enclosures. [See the notation](NOTATION.md).

<a id="3-navigation--peer-repositories"></a>

[Integral obstructions in Hodge](https://github.com/TheCosmicPattern/hodge/blob/main/SCENE.md) · [Relational Distinction](https://github.com/TheCosmicPattern/relational-distinction/blob/main/lean/CROSS_KERNEL_MAP.md) · [Exact Residuals](https://github.com/TheCosmicPattern/exact-residuals) · [TheCosmicPattern](https://github.com/TheCosmicPattern/TheCosmicPattern)
