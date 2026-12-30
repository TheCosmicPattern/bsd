#!/usr/bin/env python3
"""B7. Which observations determine a twist's root number?

PARI/GP supplies the actual twists. Two pairs of observations suffice
on this list, but only one leaves the source discriminant ambiguous.
The labels draw on Haspelmath, Cysouw and Idiatov. The mathematical
test uses Reiter's minimal hitting sets on the actual disagreements.

Check point identities exactly and the Néron–Tate pivots numerically.
B2, B5 and B8 supply the separate descent, derivative and basis evidence.
The rank calculation here tests the implications of the given premises.
"""
from __future__ import annotations

from collections import defaultdict
from decimal import Decimal
from fractions import Fraction
import subprocess
import sys
from typing import Any, Dict, FrozenSet, Iterable, List, Set, Tuple

if not __debug__:
    raise SystemExit("Refuse to run with -O (assertions must stay active).")

INTERROGATIVES_10: Tuple[str, ...] = (
    "WHO", "WHAT", "WHEN", "WHERE", "WHY", "HOW", "WHICH", "WAY", "WITH", "WHETHER",
)


def _antichain(edges: Iterable[FrozenSet[int]]) -> List[FrozenSet[int]]:
    out: List[FrozenSet[int]] = []
    for e in sorted(set(edges), key=lambda s: (len(s), tuple(sorted(s)))):
        if not any(p <= e for p in out):
            out.append(e)
    return out


def _minimal_transversals(edges: Iterable[FrozenSet[int]]) -> List[FrozenSet[int]]:
    clutter = _antichain(edges)
    if any(not e for e in clutter):
        return []
    current = [frozenset()]
    for e in clutter:
        nxt: Set[FrozenSet[int]] = set()
        for ch in current:
            if ch & e:
                nxt.add(ch)
            else:
                for it in sorted(e):
                    nxt.add(ch | {it})
        current = _antichain(nxt)
    return current


def main() -> int:
    # 1. Exact 3-state ramified-OFF orthogonal idempotent algebra over Q
    e_p = lambda c: Fraction(c * c + c, 2)
    e_m = lambda c: Fraction(c * c - c, 2)
    e_0 = lambda c: Fraction(1 - c * c)
    for c in (-1, 0, 1):
        assert e_p(c) + e_m(c) + e_0(c) == 1
        assert e_p(c) ** 2 == e_p(c) and e_m(c) ** 2 == e_m(c) and e_0(c) ** 2 == e_0(c)
        assert e_p(c) * e_m(c) == 0 and e_p(c) * e_0(c) == 0 and e_m(c) * e_0(c) == 0
        assert e_p(c) - e_m(c) == c
    # Naive 2-state ramified leak failing twin: (1+0)/2 * (1-0)/2 = 1/4 != 0
    assert Fraction(1, 2) * Fraction(1, 2) == Fraction(1, 4) and e_p(0) * e_m(0) == 0

    # Exact rational 2x2 Schur regulator factorization + dependent-row rank-drop twin
    H_rat = [[Fraction(4, 5), Fraction(1, 5)], [Fraction(1, 5), Fraction(7, 5)]]
    det_rat = H_rat[0][0] * H_rat[1][1] - H_rat[0][1] * H_rat[1][0]
    S2_rat = H_rat[1][1] - H_rat[0][1] * H_rat[1][0] / H_rat[0][0]
    assert det_rat == H_rat[0][0] * S2_rat and S2_rat == Fraction(27, 20)
    # Dependent twin: P3 = P1 + P2 => 3x3 Gram has det == 0
    H3_dep = [
        [Fraction(4, 5), Fraction(1, 5), Fraction(1, 1)],
        [Fraction(1, 5), Fraction(7, 5), Fraction(8, 5)],
        [Fraction(1, 1), Fraction(8, 5), Fraction(13, 5)],
    ]
    det3_dep = (
        H3_dep[0][0] * (H3_dep[1][1] * H3_dep[2][2] - H3_dep[1][2] * H3_dep[2][1])
        - H3_dep[0][1] * (H3_dep[1][0] * H3_dep[2][2] - H3_dep[1][2] * H3_dep[2][0])
        + H3_dep[0][2] * (H3_dep[1][0] * H3_dep[2][1] - H3_dep[1][1] * H3_dep[2][0])
    )
    assert det3_dep == 0

    # 2. Live PARI/GP Neron-Tate Schur regulator tower + 12 twists of 11a1
    gp_script = r"""
default(realprecision, 38);
E11 = ellinit([0,-1,1,-10,-20]);
a7 = ellap(E11, 7);
a19 = ellap(E11, 19);
if(a7!=-2 || a19!=0 || ellrootno(E11)!=1,error("base curve"));
ds = [-23, -19, -15, -8, -7, -4, -3, 1, 5, 8, 12, 13];
{
for(i=1,#ds,
  my(d=ds[i],E=ellminimalmodel(elltwist(E11,d)),c7=kronecker(d,7),c19=kronecker(d,19));
  my(w=ellrootno(E),t7=ellap(E,7),t19=ellap(E,19));
  if(w!=kronecker(d,-11) || t7!=c7*a7 || t19!=c19*a19,error("twist ",d));
  print("TWIST=", d, ",", w, ",", c7, ",", c19, ",", t7, ",", t19);
);
}
E37 = ellinit([0,0,1,-1,0]);
H37 = ellheightmatrix(E37, [[0,0]]);
print("R37=", matdet(H37));
E389 = ellinit([0,1,1,-2,0]);
H389 = ellheightmatrix(E389, [[-1,1],[0,0]]);
S389_1 = H389[1,1];
S389_2 = H389[2,2] - H389[1,2]^2 / H389[1,1];
print("R389=", matdet(H389), ",", S389_1, ",", S389_2, ",", abs(matdet(H389) - S389_1*S389_2));
E5077 = ellinit([0,0,1,-7,6]);
Q = [[1,0],[2,0],[0,2]];
P = [[-3,0],[-1,3],[11,35]];
U = [-1,0,-1;-1,-1,1;0,-1,-1];
if(abs(matdet(U))!=3,error("wrong index"));
for(j=1,3,my(R=[0]);for(i=1,3,R=elladd(E5077,R,ellmul(E5077,Q[i],U[i,j])));if(R!=P[j],error("point relation")));
H5077 = ellheightmatrix(E5077,Q);
HP = ellheightmatrix(E5077,P);
if(abs(matdet(HP)-9*matdet(H5077))>1e-32,error("Gram transport"));
print("INDEX5077=",abs(matdet(U)));
S5077_1 = H5077[1,1];
S5077_2 = H5077[2,2] - H5077[1,2]^2 / H5077[1,1];
g = H5077[1..2,3];
S5077_3 = H5077[3,3] - g~ * H5077[1..2,1..2]^(-1) * g;
print("R5077=", matdet(H5077), ",", S5077_1, ",", S5077_2, ",", S5077_3, ",", abs(matdet(H5077) - S5077_1*S5077_2*S5077_3));
P3dep = elladd(E389, [-1,1], [0,0]);
H389dep = ellheightmatrix(E389, [[-1,1],[0,0],P3dep]);
print("DEP389=", abs(matdet(H389dep)));
E234446 = ellinit([1,-1,0,-79,289]);
print("ROOTS=", ellrootno(E11), ",", ellrootno(E37), ",", ellrootno(E389), ",", ellrootno(E5077), ",", ellrootno(E234446));
quit;
"""
    proc = subprocess.run(["gp", "-q"], input=gp_script, text=True, capture_output=True, check=True)
    assert "***" not in proc.stderr and "INDEX5077=3" in proc.stdout.splitlines()
    twists: List[Tuple[int, int, int, int, int, int]] = []
    vals: Dict[str, List[Decimal]] = {}
    roots: List[int] = []
    for ln in proc.stdout.splitlines():
        if ln.startswith("TWIST="):
            twists.append(tuple(int(x) for x in ln.split("=", 1)[1].split(",")))  # type: ignore[arg-type]
        elif ln.startswith("ROOTS="):
            roots = [int(x.strip()) for x in ln.split("=", 1)[1].split(",")]
        elif ln.startswith(("R37=", "R389=", "R5077=", "DEP389=")):
            k, v = ln.split("=", 1)
            # Preserve the reported precision, including the exponent of
            # a displayed zero. These are numerical comparisons, not balls.
            assert k not in vals
            vals[k] = [Decimal(x.replace(" ", "")) for x in v.split(",")]
            print(f"{k}: {v}")

    assert len(twists) == len({t[0] for t in twists}) == 12
    assert roots == [1, -1, 1, -1, 1]
    for k, size in (("R37", 1), ("R389", 4), ("R5077", 5)):
        assert len(vals[k]) == size and vals[k][0] > 0
        if size > 1:
            assert all(value > 0 for value in vals[k][1:-1])
            assert vals[k][-1] < Decimal("1e-35")
    assert vals["DEP389"][0] < Decimal("1e-35")

    # Orders zero and one would force that same algebraic rank.
    for rank, root in enumerate(roots):
        allowed = [k for k in range(rank + 1)
                   if (-1)**k == root and (k >= 2 or k == rank)]
        assert allowed == ([rank] if rank < 4 else [2, 4])

    # Different arithmetic meanings can yield exactly the same partitions.
    reads: Dict[str, List[Any]] = {q: [] for q in INTERROGATIVES_10}
    red_label = {1: "SPLIT", -1: "INERT", 0: "RAMIFIED"}
    for d, w, c7, c19, ap7, ap19 in twists:
        reads["WHO"].append(d)                      # twist discriminant identity
        reads["WHAT"].append(ap7)                   # trace at 7, zero when ramified
        reads["WHEN"].append(ap19)                  # also zero at d=-19, where reduction is bad
        reads["WHERE"].append(d % 11)               # conductor-place residue d mod 11
        reads["WHY"].append(red_label[c7])          # p=7 reduction regime (SPLIT/INERT/RAMIFIED)
        reads["HOW"].append(c7)                     # 3-state Frobenius switch chi_d(7)
        reads["WHICH"].append(c19)                  # supersingular character coset chi_d(19)
        reads["WAY"].append(1 if d > 0 else -1)     # Archimedean sign sgn(d)
        reads["WITH"].append("ORD_7_SS_19")         # heights of the base curve
        reads["WHETHER"].append(w)                  # global root number w(E^d) = chi_d(-11)

    assert sorted(set(reads["WHAT"])) == [-2, 0, 2]   # ordinary p=7: 3-way switch
    assert sorted(set(reads["WHEN"])) == [0]          # supersingular p=19: 100% invariant

    # Distinct codomains need not cut distinct fibers.
    def same(q, i, j):
        return reads[q][i] == reads[q][j]
    for i in range(12):
        for j in range(12):
            assert same("WHAT",i,j) == same("HOW",i,j) == same("WHY",i,j)
            assert same("WHEN",i,j) and same("WITH",i,j)
    assert any(t[3] == 0 for t in twists)  # d=-19 is ramified
    # Law 1 four-face balance across all 10 faithful role bindings
    cod_sizes = {"WHY": 3, "HOW": 3, "WHICH": 3, "WAY": 2, "WHETHER": 2}
    for q in INTERROGATIVES_10:
        fib: Dict[Any, int] = defaultdict(int)
        for v in reads[q]:
            fib[v] += 1
        merged = sum(c - 1 for c in fib.values())
        Y = cod_sizes.get(q, len(fib))
        missed = Y - len(fib)
        assert merged - missed == 12 - Y

    # A selection must separate every pair with unequal root numbers.
    # To leave some source unresolved, it must also merge two rows.
    cand = [q for q in INTERROGATIVES_10 if q not in ("WHO", "WHETHER")]
    pairs = [(i, j) for i in range(len(twists)) for j in range(i)]
    disag = {frozenset(k for k, c in enumerate(cand) if not same(c, i, j))
             for i, j in pairs if not same("WHETHER", i, j)}
    packs = {tuple(cand[k] for k in sorted(t)) for t in _minimal_transversals(disag)}
    assert packs == {("WHERE", "WAY"), ("WHERE", "WHICH")}
    for pack in packs:
        collisions = [(i, j) for i, j in pairs if all(same(k, i, j) for k in pack)]
        assert all(same("WHETHER", i, j) for i, j in collisions)
        assert bool(collisions) == ("WAY" in pack)
        if collisions:
            assert any({twists[i][0], twists[j][0]} == {1, 12} for i, j in collisions)
    print("B7 PASS: index 3, determinant ratio 9. Orders 2 and 4 survive at algebraic rank 4. "
          "Residue mod 11 with sign or character at 19 gives the root number. "
          "Only the first pair leaves some discriminants unresolved.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
