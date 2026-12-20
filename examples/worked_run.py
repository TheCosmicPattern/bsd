#!/usr/bin/env python3
"""Finite arithmetic examples for the BSD paper, including two rank-four controls."""

from fractions import Fraction
from math import gcd

if not __debug__:
    raise SystemExit("Refuse optimized Python: all checks must remain active.")



def main() -> None:
    print("=== BSD: Integral Homotopy, Binary Height Wall & Honda Height-2 Tour ===")
    print("1. Which multiplier first sends every class of the quotient to zero?")
    for a, b, expected in [(1, 4, 4), (2, 2, 2)]:
        classes = [(x, y) for x in range(a) for y in range(b)]
        exponent = next(m for m in range(1, a*b + 1)
                        if all((m*x) % a == 0 and (m*y) % b == 0 for x, y in classes))
        assert len(classes) == 4 and exponent == expected
        print(f"   diag({a},{b}): {len(classes)} classes, least multiplier {exponent}.")
    print("2. Binary Height Wall (Theorem H2): on any 2-torsion group (2x=0),")
    print("   every real bilinear pairing obeys 2*B(x,y) = B(2x,y) = 0 => B == 0.")
    print("3. Reference values for 11a1 (y^2 + y = x^3 - x^2 - 10x - 20).")
    print("   The B4 calculation in explore/verification/verify_bsd_arithmetic_and_honda.py uses PARI/GP.")
    print("   ordinary p=7 (h=1): v_7(a! u_a) = [0, 0, 0] (zero carry gain);")
    print("   supersingular p=2 (h=2, a_2=-2): v_2(a! u_a) = [2, 5, 6, 9, 10] (>= 2m linear gain).")
    a4 = Fraction(68923, 100)
    for sign, expected in [(-1, "real"), (0, "coincident"), (1, "imaginary")]:
        a2 = Fraction(sign, 10**101)
        eta = -a2/a4
        # Evaluate at y=z². Negative y is the imaginary-axis reading.
        def polynomial(y):
            return y*(a4*y + a2)

        for y in (Fraction(1, 10**106), abs(eta), Fraction(1, 10**102)):
            product = polynomial(y)*polynomial(-y)
            assert product == a4**2*y**2*(y**2-eta**2)
            if y > 0:
                assert (product < 0) == (y < abs(eta))
                assert (product == 0) == (y == abs(eta))
        small = Fraction(1, 10**106)
        axis = "real" if polynomial(small) < 0 else "imaginary" if polynomial(-small) < 0 else "coincident"
        assert axis == expected and polynomial(eta) == 0
        print(f"4. Quadratic coefficient sign {sign:+d}: {axis}. "
              f"Sum of squared roots is {-2*sign}/(68923 x 10^99).")

    bound = 10**100
    radius = Fraction(1, bound)
    for center in (0, 1):
        for side in (-1, 1):
            boundary = Fraction(center*bound + side, bound)
            nearer = Fraction(center*(bound+1) + side, bound+1)
            assert abs(boundary-center) == radius and 0 < abs(nearer-center) < radius
    assert gcd(2**400, 3**300) == 1
    print("5. Within strict radius 10^-100 of 0 or 1, the first other rationals have denominator 10^100+1.")
    print("   If the same reduced denominator divides both 2^400 and 3^300, it must be 1.")
    print("WORKED RUN PASSED.")


if __name__ == "__main__":
    main()
