#!/usr/bin/env python3
"""
verify_bsd_arithmetic_and_honda.py -- Standalone exact + PARI/GP verifier for
the BSD Integral Homotopy, Binary Height Wall, Honda Height-2 Carry Gain, and
Multi-Rank Elliptic Curve Suite (ranks 0..4).

B2 supplies the ranks and group data. B5 verifies the signs at those
orders. B8 needs both the normalization and the basis at the same curve.
Use --balls to print each stored midpoint and radius as exact dyadics.
  B1. Exact Smith-vs.-determinant separation: diag(1,4) vs diag(2,2) both have
      det = 4 yet distinct least integral annihilators 4 vs 2; infinite-support
      torsion failing twin (bigoplus Z/p has every primary part finite yet no M).
  B2. Live PARI/GP 2-descent across benchmark curves of ranks 0, 1, 2, 3, 4:
      11a1, 37a1, 389a1, 5077a1, 234446a1 -> exact Sha[2^inf] = 0 on all five,
      vs. quadratic-twist failing twin y^2 = x^3 - 17^2 x -> Sha[2^inf] = (Z/2)^2!
  B3. Live PARI/GP quadratic-twist trace flip a_p(E^d) = (d/p) * a_p(E) on 11a1
      twisted by d = -3 (proving radix-cycle carriers blind to a_p sign fail!).
  B4. Live PARI/GP formal-group exponential valuation dichotomy on 11a1:
      ordinary p = 7 (a_7 = -2, h = 1): v_7(a! u_a) = 0 (stall);
      supersingular p = 2 (a_2 = -2, h = 2): compare the five measured valuations with 2m.
  B5. Outward Arb enclosures for completed derivatives through algebraic rank four.
      At 234446a1 the fourth derivative is positive and the second has modulus
      below 2e-100. Counting the four central zeros does not decide coincidence.
  B8. Exact finite saturation, full regulators, two-component real periods
      and normalized completed coefficients at ranks one through four.
"""
from __future__ import annotations

if not __debug__:
    raise SystemExit("Refuse optimized Python: all checks must remain active.")


import math
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt
import shutil
import subprocess
import sys


# Conductor, model, rank, torsion order, Tamagawa product, B5 coefficient count.
# Keep the basis certificates below independent of the model coefficients.
CURVES = [
    [11, [0,-1,1,-10,-20], 0, 5, 5, 200],
    [37, [0,0,1,-1,0], 1, 1, 1, 400],
    [389, [0,1,1,-2,0], 2, 1, 1, 1400],
    [5077, [0,0,1,-7,6], 3, 1, 1, 4500],
    [234446, [1,-1,0,-79,289], 4, 1, 2, 22000],
]


def evidence(label, value):
    # These are the two stored numbers, including a nonzero uncertainty
    # even when the interval contains zero. Neither is a point estimate.
    if "--balls" in sys.argv[1:]:
        parts = []
        for item in (value.mid(), value.rad()):
            numerator, exponent = item.man_exp()
            parts.append(f"{numerator}*2^{exponent}")
        print(label, " +/- ".join(parts))


def check_b1_smith_and_support():
    """B1: Size, exponent and the number killed by doubling."""
    def profile(diagonal):
        return math.prod(diagonal), math.lcm(*diagonal), math.prod(gcd(2,n) for n in diagonal)

    assert profile((1,4)) == (4,4,2)
    assert profile((2,2)) == (4,2,4)
    assert profile((4,4)) == (16,4,4)
    assert profile((4,2,2)) == (16,4,8)
    # Infinite-support failing twin: for any candidate M > 0, choose prime p > M;
    # Z/pZ is finite primary yet M does not annihilate Z/pZ!
    for M in (2, 12, 360, 10007):
        p = M + 1
        while any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            p += 1
        assert M % p != 0
    return "B1 PASS: Smith-vs-det (det=4, exponents 4 vs 2) & infinite-support primary failing twin verified"


def check_b2_b3_b4_pari_live():
    """B2, B3, B4: Live PARI/GP 2-descent, quadratic twist, and Honda h=1 vs h=2 formal group."""
    gp = shutil.which("gp")
    assert gp is not None, "PARI/GP (gp) required for B2-B4"
    script = f"curves={CURVES};" + r"""
{
for(i=1, #curves,
  N = curves[i][1]; coeff = curves[i][2]; r_exp = curves[i][3];
  t_exp = curves[i][4]; tam_exp = curves[i][5];
  E = ellinit(coeff);
  if(ellglobalred(E)[1]!=N, error("B2 conductor mismatch"));
  rk = ellrank(E);
  if(rk[1] != r_exp || rk[2] != r_exp || rk[3] != 0, error("B2 rank/sha mismatch at N=", N));
  t = elltors(E)[1];
  tam = ellglobalred(E)[3];
  if(t != t_exp || tam != tam_exp, error("B2 tors/tam mismatch at N=", N));
);
\\ Failing twin: y^2 = x^3 - 17^2 x has rank 0 and Sha[2^inf] = (Z/2)^2 (s = 2)!
E_twin = ellinit([0,0,0,-289,0]);
rk_twin = ellrank(E_twin);
if(rk_twin[1] != 0 || rk_twin[2] != 0 || rk_twin[3] != 2, error("B2 Sha=(Z/2)^2 twin failed"));
print("B2 PASS: PARI 2-descent Sha[2^inf]=0 on ranks 0..4 (11a1..234446a1); 17-twist twin Sha[2^inf]=(Z/2)^2");

\\ B3: Quadratic twist trace flip a_p(E^d) = (d/p) * a_p(E) on 11a1 twisted by d = -3:
E11 = ellinit(curves[1][2]);
E11t = ellinit(elltwist(E11, -3));
flips = []; tested = [];
forprime(p=2, 47,
  if(p != 11,
    ap = ellap(E11, p);
    apt = ellap(E11t, p);
    leg = kronecker(-3, p);
    if(apt != leg * ap, error("B3 twist flip failed at p=", p));
    tested = concat(tested,p);
    if(leg == -1 && ap != 0, flips=concat(flips,p));
  );
);
if(tested!=select(p->p!=11,primes([2,47])) || !#flips,error("B3 incomplete comparison"));
print("B3 PASS: twist at all good primes through 47, strict sign flips at ", flips);

\\ B4: Honda height h=1 (ordinary p=7) vs height h=2 (supersingular p=2) formal-group exponential on 11a1:
if(ellap(E11,2)!=-2 || ellap(E11,7)!=-2, error("B4 trace mismatch"));
L = ellformallog(E11, 25);
U = serreverse(L);
for(m=1, 3,
  a = 1 + 6*m;
  if(valuation(a! * polcoeff(U, a), 7) != 0, error("B4 ordinary p=7 stall violated"));
);
v2s = vector(5, m, valuation((1 + 3*m)! * polcoeff(U, 1 + 3*m), 2));
for(m=1, 5,
  if(v2s[m] != [2,5,6,9,10][m] || v2s[m] < 2*m, error("B4 supersingular p=2 Honda gain violated"));
);
print("B4 PASS: 11a1 formal-group exp valuations: ordinary p=7 stall [0,0,0] vs supersingular p=2 gain ", v2s, " (>= 2m)");
}
quit;
"""
    res = subprocess.run([gp, "-q"], input=script, capture_output=True, text=True, check=False)
    assert res.returncode == 0 and "***" not in res.stderr and "***" not in res.stdout, (
        f"PARI/GP failed:\nSTDOUT:\n{res.stdout}\nSTDERR:\n{res.stderr}"
    )
    results = [line.strip() for line in res.stdout.splitlines() if line.strip()]
    assert [row.split()[0] for row in results] == ["B2", "B3", "B4"]
    return results


def mellin_moments(an, conductor, orders, degree, shells):
    """Arb Taylor integration on t in [a,2a]. Compare the paper's B5 tail bounds."""
    from flint import arb, arb_series, ctx

    old_cap = ctx.cap
    ctx.cap = degree
    try:
        b = 2*arb.pi()/arb(conductor).sqrt()
        totals = {r: arb(0) for r in orders}
        for sh in range(shells):
            a = 1 << sh
            c = arb(3*a)/2
            # Series variable x=t/c-1 has |x|<=1/3. Coefficients are
            # sums of a_n exp(-bnc) (-bnc)^k/k!, rounded outwards.
            first = min(len(an), (len(an)+a-1)//a)
            terms = [arb(0)]*degree
            for n, coeff in enumerate(an[:first], 1):
                if not coeff:
                    continue
                v = -b*n*c
                term = coeff*v.exp()
                for k in range(degree):
                    terms[k] += term
                    term = term*v/(k+1)
            poly = arb_series(terms, prec=degree)
            logt = arb_series([c, c], prec=degree).log()
            q = (-b*a).exp()
            tail = 2*q**(first+1)*((first+1)/(1-q)+q/(1-q)**2)
            z = (-b*c/3).exp()
            for r in orders:
                p = poly * logt**r
                integral = 2*c*sum(p[k]/((k+1)*3**(k+1)) for k in range(0, degree, 2))
                # Cauchy on |x|=2/3, geometric remainder on |x|<=1/3.
                bound = 2*z/(1-z)**2 * ((3*c).log()+4)**r
                error = a*(bound/2**(degree-1) + tail*arb(2*a).log()**r)
                totals[r] += 2*(integral+arb(0, error.upper()))
        u = b/2
        z = (-u*(1 << shells)).exp()
        for r in orders:
            error = 4*math.factorial(r)/u**(r+1)*z/(1-z)
            totals[r] += arb(0, error.upper())
        return totals
    finally:
        ctx.cap = old_cap


def check_cluster(an, N, coarse):
    from flint import arb, ctx

    old = ctx.prec
    try:
        ctx.dps = 160
        moments = mellin_moments(an, N, (0, 2, 4), 400, 16)
        assert moments[0].contains(0) and moments[2].contains(0)
        assert abs(moments[2]) < arb(2)/10**100
        assert 16541 < moments[4] < 16542 and moments[4].overlaps(coarse)
        assert 689 < moments[4]/24 < 690
        b = 2*arb.pi()/arb(N).sqrt()
        assert 4*(1/b+1/b**2)/(b.exp()-1) < 2000000
        from fractions import Fraction as Q
        inner, outer = Q(1,10**102), Q(1,10000)  # squared radii
        assert Q(1,10**100)/inner + 2000000*outer/(1-outer) < 689
        assert 2000000*((1-outer)**-2 - 1) < 401
        # All three configurations satisfy the same coefficient margins.
        a4 = Q(68923,100)
        assert 689 < a4 < 690 and 16541 < 24*a4 < 16542
        for sign in (-1, 0, 1):
            a2 = Q(sign,10**101)
            assert abs(2*a2) < Q(2,10**100)
            y0 = -a2/a4
            assert a2+a4*y0 == 0 and abs(y0) < inner
            assert (y0 == 0) == (sign == 0)
            for y in (abs(y0)/2, abs(y0), inner, outer):
                product = (a4*y*y+a2*y)*(a4*y*y-a2*y)
                assert (product < 0) == (0 < y < abs(y0))
                assert (product == 0) == (y == 0 or y == abs(y0))
        for r, value in moments.items():
            evidence(f"B5 N={N} derivative {r}", value)
        print("B5 cluster: |second| < 2/10^100, 16541 < fourth < 16542. Coincidence undecided.")
        return moments[4]
    finally:
        ctx.prec = old


# b2,b4,b6,b8 in Y^2 = g(x), Y = 2y+a1*x+a3. The table lists (x,y).
BASES = [
    (37, (0,-2,1,-1), [(0,0)], 2),
    (389, (4,-4,1,-3), [(-1,1),(0,0)], 1),
    (5077, (0,-14,25,-49), [(1,0),(2,0),(0,2)], 1),
    (234446, (-3,-158,1156,-7108), [(4,3),(5,-2),(6,-1),(8,7)], 256),
]


def basis_test(N, invariants, points, M, derivative, model, tam):
    b2,b4,b6,b8 = invariants
    a1,a2,a3,a4,a6 = model
    assert (b2,b4,b6) == (a1*a1+4*a2,2*a4+a1*a3,a3*a3+4*a6)
    assert b2*b6-b4*b4 == 4*b8
    disc = -b2*b2*b8-8*b4**3-27*b6**2+9*b2*b4*b6
    prime = N if N != 234446 else N//2
    assert disc == prime*(4 if N==234446 else 1)
    assert all(prime%i for i in range(2,isqrt(prime)+1))

    def g(x):
        return 4*x**3+b2*x*x+2*b4*x+b6

    def X(x):
        return x**4-b4*x*x-2*b6*x-b8

    # Only at the odd bad prime can a finite primitive pair have
    # both coordinates divisible by an odd prime.
    bad = [i for i in range(prime) if g(i)%prime==X(i)%prime==0]
    assert len(bad)==1
    for i in bad:
        assert (12*i*i+2*b2*i+2*b4)%prime==0 and g(i)%(prime**2)!=0
    assert all(X(x)%2 or g(x)%2 or (N==234446 and X(x)%8==4) for x in range(8))
    if N == 234446:
        assert 158*4*((7108-22)*64-1875*63)*64 > (2312*64-500*63)**2
    else:
        assert -b8-F(b6*b6,-b4) >= F(1,M)

    def add(P,R):
        if P is None or R is None:
            return R if P is None else P
        x,y = P
        u,v = R
        if x==u and y==-v:
            return None
        slope = (v-y)/(u-x) if x!=u else (12*x*x+2*b2*x+2*b4)/(2*y)
        z = (slope*slope-b2)/4-x-u
        return z, slope*(x-z)-y

    Q = [(F(x),F(2*y+a1*x+a3)) for x,y in points]
    assert all(y*y==g(x) for x,y in Q)
    r = len(Q)
    multiples = []
    for P in Q:
        row = {0:None}
        for i in range(1,5):
            row[i] = add(row[i-1],P)
            x,y = row[i]
            row[-i] = (x,-y)
        multiples.append(row)

    def combine(indices):
        R = None
        for row,index in zip(multiples,indices):
            R = add(R,row[index])
        return R

    # No nonempty binary sum can be twice a rational point: exclude
    # a projective rational preimage by reduction modulo one prime.
    obstructions = []
    for bits in product(range(2),repeat=r):
        if not any(bits):
            continue
        x,_ = combine(bits)
        a,b = x.numerator,x.denominator
        for p in range(3,18,2):
            if all(p%i for i in range(2,isqrt(p)+1)) and b%p and all(
                    (b*X(i)-a*g(i))%p for i in range(p)):
                obstructions.append(p)
                break
        else:
            raise AssertionError((N,bits))
    B = max(1+abs(b4)+2*abs(b6)+abs(b8),4+abs(b2)+2*abs(b4)+abs(b6))
    certificate = M**64 * B**r
    for row in multiples:
        x = row[4][0]
        certificate *= max(abs(x.numerator),x.denominator)**3
    limit = 1
    while (limit+1)**192 <= certificate:
        limit += 1
    assert (limit+1)**192 > certificate

    # Enumerate x=a/b in lowest terms, including nonsquare b.
    small = set()
    for b in range(1,limit+1):
        for a in range(-limit,limit+1):
            if gcd(a,b)!=1:
                continue
            n = b*(4*a**3+b2*a*a*b+2*b4*a*b*b+b6*b**3)
            if n>=0 and isqrt(n)**2==n:
                small.add((F(a,b),F(isqrt(n),b*b)))
    hits = {}
    for indices in product(range(-3,4),repeat=r):
        P = combine(indices)
        if P in small:
            hits[P] = indices
    assert hits.keys()==small, (N, limit,small-hits.keys())
    assert (B,limit,len(small)) == [(9,1,3),(17,1,3),(114,1,3),(9579,26,21)][r-1]
    assert len(obstructions)==2**r-1 and max(obstructions)<=17
    # Recheck the recovered coordinates in the original model.
    for (x,Y), coeffs in hits.items():
        y = (Y-a1*x-a3)/2
        assert y*y+a1*x*y+a3*y == x**3+a2*x*x+a4*x+a6
        assert combine(coeffs) == (x,Y)

    from flint import arb, arb_mat, fmpz

    def height(P):
        # Primitive duplication. The proof excludes odd common factors
        # and bounds the 2-part by 4, so no large gcd is needed.
        x = P[0]
        a,b = fmpz(x.numerator), fmpz(x.denominator)
        for step in range(8):
            c = a**4-b4*a*a*b*b-2*b6*a*b**3-b8*b**4
            d = b*(4*a**3+b2*a*a*b+2*b4*a*b*b+b6*b**3)
            common = gcd(4,int(c%4),int(d%4))
            a,b = c//common,d//common
            assert b>0 and (a%2 or b%2)
            if step<2:
                check = add(P,P)
                assert a*check[0].denominator == b*check[0].numerator
                P = check
        error = (-arb(M).log()).union(arb(B).log())/3
        coarse = (arb(max(abs(a),b)).log()+error)/4**8
        # Only the last curve can have cancellation at two.
        # On it an odd numerator stays odd under duplication.
        assert a>0 and (N!=234446 or a%2)
        u = arb(b)/arb(a)
        log_a = arb(a).log()
        for _ in range(8,180):
            scale = 1-b4*u**2-2*b6*u**3-b8*u**4
            assert scale>0
            u = u*(4+b2*u+2*b4*u**2+b6*u**3)/scale
            log_a = 4*log_a+scale.log()
        maximum = (1+u+abs(1-u))/2
        fine = (log_a+maximum.log()+error)/4**180
        assert fine.overlaps(coarse)
        return fine


    heights = list(map(height,Q))
    gram = [[None]*r for _ in Q]
    for i in range(r):
        gram[i][i] = heights[i]
        for j in range(i):
            gram[j][i] = gram[i][j] = (height(add(Q[i],Q[j]))-heights[i]-heights[j])/2
    regulator = arb_mat(gram).det()
    if N==234446:
        cols = [(1,0,-1,-1),(1,0,0,1),(0,1,1,0),(0,1,0,1)]
        for col,(x,y) in zip(cols,[(-10,7),(-9,19),(-8,23),(0,17)]):
            assert combine(col)==(x,2*y+x)
        from flint import fmpz_mat
        assert abs(fmpz_mat(cols).det())==3
        from itertools import combinations
        from math import prod as prod_int
        symbols = {}
        for p in (5, 11, 13, 17, 29, 313):
            assert disc % p and all(p % i for i in range(2, isqrt(p)+1))
            def plus(P, R):
                if P is None or R is None:
                    return R if P is None else P
                x, y = P
                u, v = R
                if x == u and (y+v) % p == 0:
                    return None
                t = ((v-y)*pow(u-x, -1, p) if x != u else
                     (12*x*x+2*b2*x+2*b4)*pow(2*y, -1, p)) % p
                z = ((t*t-b2)*pow(4, -1, p)-x-u) % p
                return z, (t*(x-z)-y) % p

            def reduce_point(P):
                if P is None or P[0].denominator % p == 0:
                    return None
                return tuple(x.numerator*pow(x.denominator, -1, p) % p for x in P)

            E = {None} | {(x,y) for x in range(p) for y in range(p) if (y*y-g(x)) % p == 0}
            ell = 3 if p == 313 else 2
            H = {plus(P, P) if ell == 2 else plus(P, plus(P, P)) for P in E}
            assert H <= E
            local = {}
            for v in product(range(ell), repeat=r):
                R = reduce_point(combine(v))
                assert R in E
                local[v] = frozenset(plus(T, R) for T in H)
            assert len(set(local.values()))*len(H) == len(E)
            symbols[p] = local
            def code(v):
                a, b, c, d = v
                return {5: ((a+c)%2,), 11: ((a+b+d)%2,), 13: (b%2,),
                        17: ((b+c)%2, (b+d)%2), 29: (a%2, (b+c+d)%2),
                        313: ((a+b-c-d)%3,)}[p]

            # Compare every coset with its proposed coordinates, in both directions.
            labels = {}
            for v, coset in local.items():
                assert labels.setdefault(code(v), coset) == coset
            assert len(labels) == len(set(labels.values()))
            assert labels[code((0,)*r)] == H
            if p == 313:
                assert (len(E),len(H)) == (309,103)
                assert all(reduce_point(combine(c)) in H for c in cols)
                assert reduce_point(Q[0]) not in H
        ps = (5,11,13,17)
        bits = list(product(range(2), repeat=r))
        def image(S, change=False):
            inputs = bits
            if change:
                inputs = [tuple(sum(v[j]*cols[j][i] for j in range(r)) % 2
                                for i in range(r)) for v in bits]
            return {tuple(symbols[p][v] for p in S) for v in inputs}
        for k in range(4):
            for S in combinations(ps,k):
                assert len(image(S)) == prod_int(len(image([p])) for p in S)
        joint = image(ps)
        assert len(joint) == 16 and image(ps, True) == joint
        # An unattained tuple whose every restriction is attained.
        zero = (0,)*r
        ghost = tuple(symbols[p][(1,0,0,0) if p==5 else zero] for p in ps)
        assert ghost not in joint
        for i in range(4):
            assert ghost[:i]+ghost[i+1:] in image(ps[:i]+ps[i+1:])
        assert len(image((17,29))) == 16 and len(image((17,))) == len(image((29,))) == 4
        print(f"B8 joint {ps}: {len(joint)} of {prod_int(len(image([p])) for p in ps)}, "
              f"all proper projections full, ternary cosets {len(set(symbols[313].values()))}")
        # The three comparisons in the text. For each missing observation
        # exhibit a surviving nonzero deviation inside the open box.
        delta = F(1,10**101)
        for j, (x,z,y) in enumerate([(delta,delta,-delta),(delta,0,0),(0,delta,0)]):
            assert [i for i,v in enumerate((y,x+y,z+y)) if v.denominator!=1] == [j]
            assert 0 < max(abs(x),abs(z)) < F(1,10**100)
    # Three real roots in disjoint rational intervals. Include both
    # components of E(R) when integrating the minimal differential.
    roots = []
    for i in range(-192,192):
        lo,hi = F(i,16),F(i+1,16)
        if g(lo)*g(hi)>=0:
            continue
        for _ in range(400):
            mid = (lo+hi)/2
            assert g(mid)
            if g(mid)*g(lo)>0:
                lo = mid
            else:
                hi = mid
        roots.append((arb(lo.numerator)/lo.denominator).union(arb(hi.numerator)/hi.denominator))
    e3,e2,e1 = roots
    m = (e2-e3)/(e1-e3)
    assert 0<m<1
    term = arb(1)
    series = arb(0)
    for j in range(6000):
        series += term
        term *= m*(2*j+1)**2/(2*j+2)**2
    series += arb(0).union(m**6000/(1-m))
    period = 2*arb.pi()*series/(e1-e3).sqrt()
    ratio = 2*arb.pi()*derivative/(arb(N).sqrt()*math.factorial(r)*period*tam*regulator)
    # Compare with the height matrix calculated by PARI from the original
    # basis, without using that calculation to construct the enclosure.
    command = f"print(matdet(ellheightmatrix(ellinit({model}),{[list(p) for p in points]})))"
    result = subprocess.run(["gp", "-q"], input="default(realprecision, 50);\n"+command+"\n",
                            capture_output=True, text=True, check=True)
    assert not result.stderr.strip()
    reference = F(result.stdout.strip().replace(" ", ""))
    discrepancy = regulator - arb(reference.numerator)/reference.denominator
    assert regulator > 0
    for name, value in (("R",regulator), ("R-PARI",discrepancy), ("period",period), ("C_r-1",ratio-1)):
        evidence(f"B8 N={N} {name}", value)
    if N==234446:
        assert 2*arb.pi()/(arb(N).sqrt()*period*tam*regulator)<1
    if N in (5077,234446):
        assert ratio/9 < arb(1)/8
    return N, limit, len(hits), discrepancy, ratio - 1


def check_b5_mellin_arb():
    """B5: Rigorous Arb interval verification of completed L-derivatives on 11a1, 37a1, 389a1, 5077a1 and 234446a1."""
    from flint import arb, ctx

    ctx.dps = 30
    gp = shutil.which("gp")
    assert gp is not None
    gp_cmd = f"curves={CURVES};" + r"""
{
for(i=1,#curves,
  N=curves[i][1]; c=curves[i][2]; r=curves[i][3]; M=curves[i][6];
  E=ellinit(c); if(ellglobalred(E)[1]!=N,error("conductor")); w=ellrootno(E); an=ellan(E,M);
  print(N,"|",r,"|",w,"|",concat(Vec(Str(an))));
);
}
quit;
"""
    res = subprocess.run([gp, "-q"], input=gp_cmd, capture_output=True, text=True, check=True)
    assert "***" not in res.stderr and "***" not in res.stdout
    seen = []
    enclosures, certificates = [], {}
    for line in res.stdout.splitlines():
        if "|" not in line:
            continue
        N_s, r_s, w_s, an_s = line.strip().split("|", 3)
        N, r, w = int(N_s), int(r_s), int(w_s)
        assert w == ((-1) ** r), f"Root number parity mismatch on N={N}"
        an = [int(x) for x in an_s.strip("[]").split(",")]
        M = len(an)
        seen.append((N, r, M))
        b = arb(2) * arb.pi() / arb(N).sqrt()
        u = b / arb(2)
        # At T the first mode decays at least as much as mode M at 1.
        # The time and frequency tails still enter the error separately.
        n_shells = (M-1).bit_length()
        T = 1 << n_shells
        total = arb(0)
        for sh in range(n_shells):
            a_sh = 1 << sh
            b_sh = 2*a_sh
            sub = 64
            dt = arb(b_sh - a_sh) / arb(sub)
            for k in range(sub):
                t0 = arb(a_sh) + arb(k) * dt
                t1 = t0 + dt
                tbox = t0.union(t1)
                log_r = tbox.log() ** r if r > 0 else arb(1)
                s = arb(0)
                # Keep exact series cutoff M_use so dropped terms are strictly bounded:
                for n_idx, coeff in enumerate(an, 1):
                    if coeff == 0:
                        continue
                    s += arb(coeff) * (-b * arb(n_idx) * tbox).exp()
                    if n_idx * a_sh >= M:
                        # Remaining tail at this tbox is bounded by sum_{m>n_idx} 2m exp(-b m a_sh)
                        m_rem = n_idx + 1
                        em = (-b * arb(m_rem) * arb(a_sh)).exp()
                        eb = (-b * arb(a_sh)).exp()
                        rem_bound = arb(2) * em * (arb(m_rem) / (arb(1) - eb) + eb / ((arb(1) - eb) ** 2))
                        s += arb(0, rem_bound.upper())
                        break
                total += s * log_r * dt
        val = arb(2) * total
        # Add rigorous full-M series + T time tail error: |a_n| <= 2n, u = b/2, C_r = 4 * r! / u^{r+1}
        Cr = arb(4 * math.factorial(r)) / (u ** (r + 1))
        err_M = Cr * (arb(M + 1) ** (-r)) * (-u * arb(M + 1)).exp() / (arb(1) - (-u).exp())
        err_T = Cr * (-u * arb(T)).exp() / (arb(1) - (-u * arb(T)).exp())
        err_rad = (err_M + err_T).upper()
        val_cert = val + arb(0, err_rad)
        assert val_cert > arb(0), f"B5 failed to certify Lambda^({r})(1) > 0 for N={N}: {val_cert}"
        if r:
            saved = ctx.prec
            try:
                ctx.dps = 700
                derivative = (check_cluster(an,N,val_cert) if N==234446 else
                              mellin_moments(an,N,(r,),400,16)[r])
                assert derivative.overlaps(val_cert)
                assert BASES[r-1][0]==N and len(BASES[r-1][2])==r
                model, tam = CURVES[r][1], CURVES[r][4]
                assert CURVES[r][0] == N
                certificates[N] = basis_test(*BASES[r-1], derivative, model, tam)
            finally:
                ctx.prec = saved
        evidence(f"B5 N={N} coarse derivative {r}", val_cert)
        enclosures.append(f"{N} (order {r})")
    assert seen == [(N, r, M) for N, _, r, _, _, M in CURVES]
    # The paper names one example at each rank through four. Require
    # evidence from the basis calculation itself before reporting B8.
    assert [r for _, r, _ in seen] == list(range(5))
    assert set(certificates) == {n for n, _, _, _ in BASES}
    for n, result in certificates.items():
        assert result, f"missing B8 return at {n}"
        source, limit, count, discrepancy, loss = result
        assert source == n and limit and count, f"misplaced or empty B8 certificate at {n}"
        assert abs(discrepancy)<arb(1)/10**35 and abs(loss)<arb(1)/10**100
        print(f"B8 N={n}: box={limit}, pairs={count}, |R-PARI| < 10^-35, |C_r-1| < 10^-100.")
    print(f"B8 PASS: {len(certificates)} basis and normalization comparisons executed.")
    return "B5 PASS: Arb certified positive derivatives at " + ", ".join(enclosures)


def check_b6_twist_scene_and_ramified_idempotents():
    """B6: 3^k ramified-OFF orthogonal idempotents + live 12-twist PARI/GP scene on 11a1
    verifying w(E^d) = chi_d(-11) w(E), (-1)^{r_an} = w, supersingular p=19 invariance,
    and ordinary p=7 split/inert/ramified 3-way switching."""
    from fractions import Fraction
    import itertools

    e_p = lambda c: Fraction(c * c + c, 2)
    e_m = lambda c: Fraction(c * c - c, 2)
    e_0 = lambda c: Fraction(1 - c * c, 1)
    for c1, c2 in itertools.product((-1, 0, 1), repeat=2):
        vals = [f1(c1) * f2(c2) for f1 in (e_p, e_m, e_0) for f2 in (e_p, e_m, e_0)]
        assert sum(vals) == 1 and sorted(vals) == [0] * 8 + [1]
    # Failing twin: linear mask (1+c1)(1-c2)/4 leaks +1/4 on ramified state (0, 0)!
    assert Fraction((1 + 0) * (1 - 0), 4) == Fraction(1, 4) != 0

    gp = shutil.which("gp")
    assert gp is not None
    gp_script = f"E0=ellinit({CURVES[0][1]});" + r"""
{
w0 = ellrootno(E0);
ds = [-23, -19, -15, -7, -3, 1, 5, 8, 12, 13, 17, 21];
even_cnt = 0; odd_cnt = 0; split7 = 0; inert7 = 0; ram7 = 0;
same_key = [];
for(i=1, #ds,
  d = ds[i];
  Ed = ellminimalmodel(elltwist(E0, d));
  wd = ellrootno(Ed);
  pred = kronecker(d, -11) * w0;
  if(wd != pred, error("B6 rootno cocycle failed"));
  rk = ellanalyticrank(Ed)[1];
  if((rk % 2) != ((1 - wd)/2), error("B6 parity mismatch"));
  if(rk % 2 == 0, even_cnt++, odd_cnt++);
  if(ellap(Ed, 19) != 0, error("B6 supersingular p=19 not invariant"));
  a7 = ellap(Ed, 7);
  if(d%11==10 && kronecker(d,19)==-1, same_key=concat(same_key,[[d,wd]]));
  if(a7 == -2, split7++);
  if(a7 ==  2, inert7++);
  if(a7 ==  0, ram7++);
);
if(Set(same_key)!=Set([[-23,1],[21,-1]]),error("B6 lost the equal-key pair with opposite root numbers"));
if(even_cnt < 5 || odd_cnt < 5 || split7 < 3 || inert7 < 5 || ram7 < 2, error("B6 insufficient twist spread"));
print("B6 PASS: 3^2 ramified-OFF idempotents (linear twin leaks 1/4) + 12-twist 11a1 PARI scene (even=", even_cnt, ", odd=", odd_cnt, ", p=19 ss invariant 12/12, p=7 split/inert/ram=", split7, "/", inert7, "/", ram7, ")");
}
quit;
"""
    res = subprocess.run([gp, "-q"], input=gp_script, capture_output=True, text=True, check=False)
    assert res.returncode == 0 and "***" not in res.stderr and "***" not in res.stdout, (
        f"B6 PARI failed:\n{res.stdout}\n{res.stderr}"
    )
    assert res.stdout.strip().startswith("B6 PASS")
    return res.stdout.strip()


def main() -> int:
    print(check_b1_smith_and_support())
    for line in check_b2_b3_b4_pari_live():
        print(line)
    print(check_b5_mellin_arb())
    print(check_b6_twist_scene_and_ramified_idempotents())
    print("ALL BSD ARITHMETIC, HONDA & MELLIN CHECKS PASSED (B1-B6, B8).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
