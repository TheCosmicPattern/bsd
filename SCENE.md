# Scene-as-Carrier Audit — Birch and Swinnerton-Dyer

- **Native Scene:** Rational elliptic curves $E/\mathbb{Q}$ with integral Selmer/analytic complexes $C_{\mathrm{an}}(E), C_{\mathrm{sel}}(E)$, Kummer exact sequences, Poitou–Tate duality, real Néron–Tate height pairings, and local formal groups $\widehat{E}/\mathbb{Z}_p$ of height $h \in \{1, 2\}$.
- **Retired Carriers:** Weight-0 radix cycles treated as Frobenius generators (only package supplied $A_p$ via `Theorem FH`), reduced determinants ignoring Smith normal form, and $\mathbb{F}_2$/$E[2]$ carriers treated as real height pairings (refuted by `Theorem 2(a)`).

| Admissible Scene | Reading / Operator | Target | Preserved Offset / Law | Explicit Failing Twin |
| :--- | :--- | :--- | :--- | :--- |
| Bounded $\mathbb{Q}$-acyclic $\mathbb{Z}$-complex | Integral homotopy $dH+Hd=MI$ | Global prime support of $H^i$ | Finite support $\mid M$; Bezout $\gcd(M_1, M_2)$ (`Thm 1`) | `diag(1,4)` vs `diag(2,2)`; $\bigoplus_p \mathbb{Z}/p$ (`B1`) |
| Exponent-2 torsion $E[2]$ vs. $E(\mathbb{Q})$ | Bi-additive pairing $B \to \mathbb{R}$ | Néron–Tate regulator | Binary height wall $B \equiv 0$ on $E[2]$ (`Thm 2`) | Nonzero Kummer $M$-Selmer order at arbitrary $r$ (`B2`) |
| Elliptic formal group $\widehat{E}/\mathbb{Z}_p$ | Divided-power exp $a! u_a$ | Ordinary vs. supersingular carry | $h=1$ stall ($v_p = 0$) vs. $h=2$ linear gain ($\ge m p$) (`Thm 3`) | `11a1` at $p=7$ vs. $p=2$ (`B4`) |
| Cremona benchmarks `r = 0..4` | PARI 2-descent + Arb Mellin | $\mathrm{III}[2^\infty]$ & analytic rank | $\mathrm{III}[2^\infty] = 0$, $\Lambda^{(r)}(1) > 0$ (`Prop. 4`) | $y^2 = x^3 - 17^2 x$ ($\mathrm{III}[2^\infty] = (\mathbb{Z}/2)^2$); twist $E^{-3}$ (`B2`–`B3`) |
| Full twist family $\{E^d\}$ & primes $p$ | $w(E^d) = \chi_d(-N)w(E)$ & $3^k$ idempotents | Parity cocycle & ramified isolation | Supersingular $p=19$ invariant `12/12`; ordinary $p=7$ switches `(+1,-1,0)` (`Thm 5`) | Linear mask leaks $+1/4$ on ramified `(0,0)` (`B6`) |
| Faithful 10-role twist + height-pairing scene & rank `0..3` closure | Schur regulator tower $\det H_r = \prod S_j$, Reiter packing, GZK + root-number + Arb closure | Rank independence, global parity, & exact `r=0..3` rank equality | Live `37a1`/`389a1`/`5077a1` Schur towers; size-$2$ `L1c` packing `('WHERE','WAY')` = `(d mod 11, sgn(d))`; `r_an = r_alg` closed on `r=0..3` (`Thm 6–7`) | Dependent $P_3 = P_1+P_2$ collapses $\det H_3 \to 0$; `r=4` (`234446a1`) isolates `L''(1)=0` wall (`B7`) |
| Arbitrary $E/\mathbb{Q}$ ($r \ge 2$) | All-place comparison $j_E$ | Full BSD formula | Acyclic cone + finite-support $q_E$ | Tracked `open` in `THEOREM_DAG.json` (`LTX-0`) |

## What rank-parity and the attained analytic upper bound actually determine

Under the four hypotheses of [bsd_rank_0123_gzk_closure_logic](lean/BSDKernel/HomotopyAndWalls.lean)—an established algebraic rank r, analytic rank a≤r, matching parity, and the implications a=0⇒r=0 and a=1⇒r=1—the complete remaining candidate set for r≥2 is

    { r−2j : 0≤j≤floor(r/2)−1 }.

This follows directly by intersecting [0,r] with the parity class and removing 0,1. The set has floor(r/2) elements; equality is forced for r=2,3 and not for any r≥4. There is a precise differentiated next analytic reading: for completed L-function centered at 1 with the supplied functional-equation sign, vanishing of all same-parity derivatives of orders 2,4,...,r−2 (even r) or 3,5,...,r−2 (odd r), combined with the given rank upper bound, forces rank equality. A lower derivative that is nonzero selects the first such order. At r=4 the sole order is 2; at r=5 the sole order is 3. At r≥6 a single vanishing derivative of order r−2 no longer suffices: the even function t² (or odd t³ for r≥7) satisfies the corresponding parity and has that vanishing derivative while its order remains smaller than r. If the lower-order vanishing is separately known, parity can again make one new reading decisive.

This is an exact logical/analytic consequence of the stated inputs. It is neither an unconditional rank-equality theorem for arbitrary curves nor a proof of the full BSD formula. The integral part also has a useful companion: the [trace obstruction quotient](https://github.com/TheCosmicPattern/hodge/blob/main/SCENE.md#retain-the-integral-trace-obstruction-instead-of-dividing-it-away) shows explicitly how a scalar annihilator can coexist with a nontrivial quotient of exponent dividing that scalar; this is why one must retain actual integral classes and not just ranks or determinants.
