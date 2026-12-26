# Integral Homotopies, Modular Homology & Rank-4 Lattice Readings

> **Navigation:** [`TheCosmicPattern`](https://github.com/TheCosmicPattern/TheCosmicPattern) › [`bsd`](README.md) › **`SCENE.md`** · [Worked Example](examples/worked_run.py) · [Reviewer Guide](FOR_REVIEWERS.md) · [Open Statements](OPEN_STATEMENTS.md)

- **Native Scene:** Rational elliptic curves $E/\mathbb{Q}$ with integral Selmer/analytic complexes $C_{\mathrm{an}}(E), C_{\mathrm{sel}}(E)$, Kummer exact sequences, Poitou–Tate duality, real Néron–Tate height pairings, and local formal groups $\widehat{E}/\mathbb{Z}_p$ of height $h \in \{1, 2\}$.
- **Retired Carriers:** Weight-0 radix cycles treated as Frobenius generators (only package supplied $A_p$ via `Theorem FH`), reduced determinants ignoring Smith normal form, and $\mathbb{F}_2$/$E[2]$ carriers treated as real height pairings (refuted by `Theorem 2(a)`).

| Admissible Scene | Reading / Operator | Target | Preserved Offset / Law | Explicit Failing Twin |
| :--- | :--- | :--- | :--- | :--- |
| Bounded $\mathbb{Q}$-acyclic $\mathbb{Z}$-complex | Integral homotopy $dH+Hd=MI$ | Global prime support of $H^i$ | Finite support $\mid M$; Bezout $\gcd(M_1, M_2)$ (`Thm 1`) | `diag(1,4)` vs `diag(2,2)`; $\bigoplus_p \mathbb{Z}/p$ (`B1`) |
| Exponent-2 torsion $E[2]$ vs. $E(\mathbb{Q})$ | Bi-additive pairing $B \to \mathbb{R}$ | Néron–Tate regulator | Binary height wall $B \equiv 0$ on $E[2]$ (`Thm 2`) | Nonzero Kummer $M$-Selmer order at arbitrary $r$ (`B2`) |
| Elliptic formal group $\widehat{E}/\mathbb{Z}_p$ | Divided-power exp $a! u_a$ | Ordinary vs. supersingular carry | $h=1$ stall ($v_p = 0$) vs. $h=2$ linear gain ($\ge m p$) (`Thm 3`) | `11a1` at $p=7$ vs. $p=2$ (`B4`) |
| Cremona benchmarks `r = 0..4` | PARI 2-descent + Arb Mellin | $\mathrm{III}[2^\infty]$ & analytic rank | $\mathrm{III}[2^\infty] = 0$, $\Lambda^{(r)}(1) > 0$ (`Prop. 4`) | $y^2 = x^3 - 17^2 x$ ($\mathrm{III}[2^\infty] = (\mathbb{Z}/2)^2$); twist $E^{-3}$ (`B2`–`B3`) |
| Quadratic twists $E^d$ by fundamental discriminants $d$, with conductor $N$ for $E$ | Global sign $w(E^d)=\chi_d(-N)w(E)$ when $\gcd(d,N)=1$. The local three-state test also admits $\chi_d(p)=0$ at ramified primes. | The global sign law and $3^k$ local idempotents for $k$ three-state readings | Supersingular $p=19$ invariant `12/12`; ordinary $p=7$ switches `(+1,-1,0)` (`Thm 5`) | Linear mask leaks $+1/4$ on ramified `(0,0)` (`B6`) |
| Faithful 10-role twist + height-pairing scene & rank `0..3` closure | Schur regulator tower $\det H_r = \prod S_j$, minimal packing, GZK + root-number + Arb closure | Rank independence, global parity, & exact `r=0..3` rank equality | Live `37a1`/`389a1`/`5077a1` Schur towers; size-$2$ minimal packing `(d mod 11, sgn(d))`; `r_an = r_alg` closed on `r=0..3` (`Thm 6–7`) | Dependent $P_3 = P_1+P_2$ collapses $\det H_3 \to 0$; `r=4` (`234446a1`) isolates `L''(1)=0` wall (`B7`) |
| 234446a1 with algebraic rank four and positive root number | $F(z)=z^2G(z^2)$ and the contour moment $J$ | Coincidence of four zeros | $G(\eta)=0$, $J=2\eta$, and $F(x)F(ix)<0$ exactly for $0<x^2<\lvert\eta\rvert$ within the tested disk | $689.23z^4\pm10^{-71}z^2$ split on different axes within the same printed margins |
| Four positive-rank point lists | Every coset reduced by the canonical height, then every rational point in the resulting box | Full regulator | Retain integer coordinates and exact addition in the original model | On 5077 and 234446, alternate lists have full rational span and index three, multiplying the determinant by nine |
| The same point on 234446a1 reduced at 5, 11, 13 and 17 | Keep its four classes modulo doubles together | Which tuples occur and which lattice? | One parity equation excludes 16 tuples. The class modulo triples at 313 has the alternate lattice as kernel. | Every proper projection is full. All reductions modulo doubles miss the index three. |
| Completed coefficients, real periods, Tamagawa factors and full regulators | Test the first nonzero normalized coefficient | Coincidence and unit value at 234446 | A reduced denominator at most $10^{100}$ forces both conclusions | Even a fourth coefficient within $10^{-100}$ of one permits a nonzero preceding coefficient |
| Arbitrary $E/\mathbb{Q}$ ($r \ge 2$) | All-place comparison $j_E$ | Full BSD formula | Acyclic cone + finite-support $q_E$ | Tracked `open` in `THEOREM_DAG.json` (`LTX-0`) |

## What rank-parity and the attained analytic upper bound actually determine

Under the four hypotheses of [`bsd_rank_0123_gzk_closure_logic`](lean/BSDKernel/HomotopyAndWalls.lean)—an established algebraic rank $r$, analytic rank $a \le r$, matching parity, and the implications $a=0 \Rightarrow r=0$ and $a=1 \Rightarrow r=1$—the complete remaining candidate set for $r \ge 2$ is

$$\{\, r - 2j : 0 \le j \le \lfloor r/2 \rfloor - 1 \,\}.$$

This follows directly by intersecting $[0,r]$ with the parity class and removing $0, 1$. The set has $\lfloor r/2 \rfloor$ elements; equality is forced for $r=2,3$ and not for any $r \ge 4$. There is a precise differentiated next analytic reading: for completed $L$-function centered at $1$ with the supplied functional-equation sign, vanishing of all same-parity derivatives of orders $2,4,\ldots,r-2$ (even $r$) or $3,5,\ldots,r-2$ (odd $r$), combined with the given rank upper bound, forces rank equality. A lower derivative that is nonzero selects the first such order. At $r=4$ the sole order is $2$; at $r=5$ the sole order is $3$. At $r \ge 6$ a single vanishing derivative of order $r-2$ no longer suffices: the even function $t^2$ (or odd $t^3$ for $r \ge 7$) satisfies the corresponding parity and has that vanishing derivative while its order remains smaller than $r$. If the lower-order vanishing is separately known, parity can again make one new reading decisive.

This is an exact logical/analytic consequence of the stated inputs. It is neither an unconditional rank-equality theorem for arbitrary curves nor a proof of the full BSD formula. The integral part also has a useful companion: the [trace obstruction quotient](https://github.com/TheCosmicPattern/hodge/blob/main/SCENE.md#retain-the-integral-trace-obstruction-instead-of-dividing-it-away) shows explicitly how a scalar annihilator can coexist with a nontrivial quotient of exponent dividing that scalar; this is why one must retain actual integral classes and not just ranks or determinants.

## Which scalar annihilators actually have an integral homotopy?

For a bounded complex of finitely generated free abelian groups, rationally acyclic, the condition that an integer $M$ annihilates every integral homology group is also **sufficient** for an integral homotopy $dH+Hd=M I$. Indeed each cycle module $Z_i$ is free and $C_i\to B_{i-1}$ splits because its image is free. In $Z_i$ choose an integral Smith basis for the boundary inclusion $B_i\hookrightarrow Z_i$. Rational acyclicity gives equal ranks, with boundary basis $d_j z_j$ for nonzero $d_j$. Lift that boundary basis into the preceding differential's domain by the splitting. The whole complex is then a direct sum of two-term free complexes whose differentials are multiplication by $d_j$. The homology annihilation condition is that every $d_j$ divides $M$. On each two-term complex send the lower-degree generator back to the higher-degree generator with coefficient $M/d_j$; the resulting homotopy has the required identity. The converse follows by applying the equation to cycles.

Thus the simultaneous divisibility conditions, or the actual integral homotopy, are the relation; one least positive generator of the annihilator ideal is only a derived reading. This strengthens the integral support implication to an equivalence for the stated complexes. It does not construct a Selmer/analytic comparison, assert that arbitrary such arithmetic objects meet the free bounded hypotheses, or determine the BSD leading term. The [trace obstruction](https://github.com/TheCosmicPattern/hodge/blob/main/SCENE.md#retain-the-integral-trace-obstruction-instead-of-dividing-it-away) supplies a different native quotient with the same need to retain integral witnesses.

## How can an attained annihilator reveal the entire finite torsion profile?

For a rationally acyclic bounded complex of finitely generated free abelian groups, the preceding integral homotopy theorem supplies a common integer annihilator $M$ of its finite homology groups when such a homotopy is given. Fix any one actual homology group $G$. Its primary groups $G_p$ vanish unless $p\mid M$. For such a prime, write $a_{p,k}=\log_p|G_p[p^k]|$ for $k\ge0$; $a_{p,0}=0$. The successive differences $b_{p,k}=a_{p,k}-a_{p,k-1}$ are exactly the numbers of cyclic $p$-power factors whose exponent is at least $k$. Indeed on one cyclic factor of order $p^e$ the kernel of multiplication by $p^k$ has $p$ times as many elements when the allowed exponent increases from $k-1$ to $k\le e$, and unchanged size thereafter; direct sums multiply the cardinalities. Thus $b_{p,k}-b_{p,k+1}$ gives the exact multiplicity at exponent $k$. Only $1\le k\le v_p(M)$ are needed, with $b_{p,v_p(M)+1}=0$; no group appears at an untested prime. Equivalently the intrinsic inclusions $G_p[p^{k-1}]\subseteq G_p[p^k]$ supply the profile via their quotient orders.

This determines the full finite abelian group up to isomorphism when the kernel counts have actually been obtained, not just its rank, order or annihilator. For the two groups $\mathbb Z/4$ and $(\mathbb Z/2)^2$, orders agree but the first kernel at 2 has size 2 versus 4. More subtly, $\mathbb Z/4\oplus\mathbb Z/4$ and $\mathbb Z/4\oplus(\mathbb Z/2)^2$ have order 16 and exponent 4 in both cases; the first kernel has size 4 versus 8. They have exact distinctions despite identical order and exponent. If only some kernel counts are available, retain the whole admitted nonnegative multiplicity system $\sum_e n_e\,\log_p|\mathbb Z/p^e[p^k]|=a_{p,k}$ for those readings instead of guessing missing exponents. A finite free complex can compute these groups in integral Smith coordinates; a determinant or a formal annihilator by itself does not compute them.

In a tower of integral comparisons, distinct orders can also accumulate by extension rather than direct sum: the [Hodge trace filtration](https://github.com/TheCosmicPattern/hodge/blob/main/SCENE.md#where-can-the-integral-obstruction-accumulate-through-a-tower) exhibits two successive order-two obstructions producing a cyclic order-four composite obstruction. This is an integral algebra return, not an asserted identification of arbitrary analytic and Selmer complexes or a proof of BSD.

### Read the torsion profile directly from modular homology

The integral groups need not have been computed first, and rational acyclicity is not needed for the underlying reading. For any bounded complex of finitely generated free abelian groups in homological grading, put
$$\beta_i=\dim_{\mathbb Q}H_i(C\otimes\mathbb Q),\qquad
a_{i,k}=\log_p|H_i(C)[p^k]|,\qquad
c_{i,k}=\log_p|H_i(C\otimes\mathbb Z/p^k)|.$$
The exact relation in every degree is
$$c_{i,k}=k\beta_i+a_{i,k}+a_{i-1,k}.$$
Indeed the integral Smith-basis splitting used above works also when some cycle generators are not in the rational boundary span. These remaining generators contribute one free summand, and each nonzero two-term Smith block $d$ in degrees $i+1,i$ contributes an integral cyclic group $\mathbb Z/d$ in degree $i$ and a modular kernel and cokernel of order $p^{\min(k,v_p(d))}$ in the two adjacent degrees. Direct sums add the logarithms.

If the free ranks are read through the rational complex itself, the displayed equation determines $a_{i,k}=c_{i,k}-k\beta_i-a_{i-1,k}$ starting below the complex with zero. Cohomological grading instead uses $i+1$ and starts above. With attained finite-torsion annihilator $M$ (for the torsion, not the free summands), the previous successive differences at its prime powers recover every integral homology group up to isomorphism. In the rationally acyclic case $\beta_i=0$, this is precisely the previous reconstruction from the modular degrees alone.

**Can the free ranks themselves be discerned from only finite modular readings?** Take the very same two free chain groups of rank one, and compare differentials 0 and multiplication by $L$. Choose any nonzero integer $L$ divisible by every queried modulus. The entire reduced complexes agree at all those moduli, not merely their homology orders: each differential becomes zero. Integrally the former has a free group in each degree and the latter has only a lower-degree cyclic group of order $|L|$ (trivial for $|L|=1$). Thus no finite collection of unbounded-modulus readings, without further actual information, can distinguish rational acyclicity from free homology. If the rank or torsion bound is attained, use it; otherwise these are genuinely different compatible complexes. This is the integral counterpart of the [unknown-support reading problem](https://github.com/TheCosmicPattern/notes/blob/main/notes/B3_SYMPY_CONFLUENT_AUDIT.md#positive-support-without-a-supplied-pole-count), where positivity and a Gram kernel supply a different kind of finite certificate.

The [Hodge trace obstruction](https://github.com/TheCosmicPattern/hodge/blob/main/SCENE.md#discern-the-trace-obstruction-through-modular-image-counts) recovers finite primary profiles even when the downstairs group already has torsion; it uses the internal multiplied images rather than adjacent-degree homology. Both results are for actual available algebraic groups and complexes, not proofs that the required geometric or arithmetic comparisons exist.

B7 distinguishes sublattice index three from height determinant ratio nine. The twist labels for trace at seven, character at seven and splitting type give the same partition. B6 and B7 each use twelve discriminants with ten shared.

For the shared cross-workshop view of why a single scalar annihilator or determinant hides non-isomorphic torsion profiles until modular homology or kernel counts are retained, see the [Atlas primordial-cleave compass](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#navigating-across-charts-chains-and-primordial-cleaves).


## What does a map carry between two known torsion profiles?

Even on $G=\mathbb Z/4$, the identity and multiplication by two have the same source and target. To recover what a homomorphism $f:G\to H$ carries, put $K=\ker f$ and retain the nested preimages $K_k=f^{-1}(H[p^k])$ on the finite primary groups. Then

$$
\log_p |(\operatorname{im} f)[p^k]|=\log_p |K_k|-\log_p|K|.
$$

Indeed restriction gives a surjection with kernel $K$. Taking successive differences as above recovers every elementary divisor of the image. Restricting the **source** first can miss all of it. Multiplication by two on $\mathbb Z/4$ kills its order-two subgroup although its entire nonzero image has exponent two. If $K$ has exponent dividing $p^a$, the exact replacement is $f(G[p^{k+a}])\cap H[p^k]$. Every lift of a target in the image killed by $p^k$ is killed by $p^{k+a}$ because its $p^k$ multiple lies in $K$. The loss of $a$ levels is sharp on the quotient from order $p^{k+a}$ to order $p^k$ for $k\ge1$. [The trace tower](https://github.com/TheCosmicPattern/hodge/blob/main/SCENE.md#how-much-lift-is-lost-in-a-tower) uses the same calculation without presuming a splitting.


### What disappears between the two filtrations?

Retain $F_{jk}=f(G[p^j])\cap H[p^k]$ and $d_{jk}=\log_p|F_{jk}|$. The mixed difference $d_{jk}-d_{j-1,k}-d_{j,k-1}+d_{j-1,k-1}$ for $j,k>0$ is the dimension over $\mathbb F_p$ of

$$
F_{jk}/(F_{j-1,k}+F_{j,k-1}).
$$

The intersection of the denominator terms is the southwest corner. Multiplication by $p$ lands there. Counting the sum proves the formula. The nonnegative entries recover the entire size table by rectangular summation from the zero axes. They vanish for $k>j$ and $j>k+a$ by order preservation and the kernel bound above. Thus the whole map locates the loss within the strip. The [tower calculation](https://github.com/TheCosmicPattern/hodge/blob/main/SCENE.md#how-much-lift-is-lost-in-a-tower) still needs the actual subgroups for a named target.
