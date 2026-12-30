# Integral homotopies, modular homology and rank-four measurements

[Paper](arxiv_submission/BSD_Residual.tex) · [Worked example](examples/worked_run.py) · [Review guide](FOR_REVIEWERS.md) · [Open questions](OPEN_STATEMENTS.md)

## When does a change of list change the answer?

**The same number of twists.** For `11a1`, the character at 7 determines the trace at 7 and conversely. At 19 the trace stays zero even for a ramified twist. In [B7](arxiv_submission/anc/verify_ten_interrogative_eversion.py), residue modulo 11 and character at 19 recover every root number by identifying the entire row. In [B6](arxiv_submission/anc/verify_bsd_arithmetic_and_honda.py) two entries change. Now $-23$ and $21$ both give $(10,-1)$ and their root numbers disagree. On both lists the residue with the **sign** of the discriminant recovers the root number while leaving $1$ and $12$ indistinguishable. See Theorem 6(c) for the proof of minimality.

**The same rational span.** An index-three change of generators multiplies the regulator by nine. On `234446a1` the parity reports of a single point at 5, 11, 13 and 17 fill every proper projection but only 16 of 32 tuples together. They still cannot detect the index. Theorem 9 uses the quotient by triples at 313. A real height pairing would lose every torsion class, and a permutation of finite order alone cannot supply a Frobenius eigenvalue of absolute value $\sqrt p$.

**The same count of central zeros.** Put $F(z)=\Lambda_E(1+z)=z^2G(z^2)$ for that curve. In $|y|\le10^{-4}$ the zero $\eta$ of $G$ gives the contour moment $2\eta$. For $0<x\le1/100$, a negative product $F(x)F(ix)$ occurs exactly for $x^2<|\eta|$. [Change the sign of the quadratic term](README.md#try-both-axes) to exchange the axes. The two controls now respect the bound $|A_2|<10^{-100}$.

The [open all-place comparison](OPEN_STATEMENTS.md) asks which integral complexes, localizations, heights and dualities would recover the first nonzero normalized coefficient. The following tests describe what a proposed comparison could establish.

## What rank-parity and the attained analytic upper bound actually determine

Under the four hypotheses of [`bsd_rank_0123_gzk_closure_logic`](lean/BSDKernel/HomotopyAndWalls.lean)—an established algebraic rank $r$, analytic rank $a \le r$, matching parity, and the implications $a=0 \Rightarrow r=0$ and $a=1 \Rightarrow r=1$—the complete remaining candidate set for $r \ge 2$ is

$$\{\, r - 2j : 0 \le j \le \lfloor r/2 \rfloor - 1 \,\}.$$

This follows directly by intersecting $[0,r]$ with the parity class and removing $0, 1$. The set has $\lfloor r/2 \rfloor$ elements; equality is forced for $r=2,3$ and not for any $r \ge 4$. There is a precise differentiated next analytic reading: for completed $L$-function centered at $1$ with the supplied functional-equation sign, vanishing of all same-parity derivatives of orders $2,4,\ldots,r-2$ (even $r$) or $3,5,\ldots,r-2$ (odd $r$), combined with the given rank upper bound, forces rank equality. A lower derivative that is nonzero selects the first such order. At $r=4$ the sole order is $2$; at $r=5$ the sole order is $3$. At $r \ge 6$ a single vanishing derivative of order $r-2$ no longer suffices: the even function $t^2$ (or odd $t^3$ for $r \ge 7$) satisfies the corresponding parity and has that vanishing derivative while its order remains smaller than $r$. If the lower-order vanishing is separately known, parity can again make one new reading decisive.

This is an exact logical/analytic consequence of the stated inputs. It is neither an unconditional rank-equality theorem for arbitrary curves nor a proof of the full BSD formula. The integral part also has a useful companion: the [trace obstruction quotient](https://github.com/TheCosmicPattern/hodge/blob/main/SCENE.md#retain-the-integral-trace-obstruction-instead-of-dividing-it-away) shows explicitly how a scalar annihilator can coexist with a nontrivial quotient of exponent dividing that scalar; this is why one must retain actual integral classes and not just ranks or determinants.

## Which scalar annihilators actually have an integral homotopy?

In the [paper, Theorem 1](arxiv_submission/BSD_Residual.tex) gives both implications for bounded rationally acyclic complexes of finitely generated free abelian groups. In a Smith block with differential $d_j$, the reverse map $M/d_j$ is integral exactly when $d_j$ divides $M$. Thus the least positive homotopy scalar is the least common multiple of the exponents of the cohomology groups. This requires the actual complex. A hypothetical comparison alone cannot determine the coefficient. Compare the [Hodge trace obstruction](https://github.com/TheCosmicPattern/hodge/blob/main/SCENE.md#retain-the-integral-trace-obstruction-instead-of-dividing-it-away).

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

[Compare questions in the workshop atlas](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#navigating-across-charts-chains-and-primordial-cleaves).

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
