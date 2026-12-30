#!/usr/bin/env python3
"""Finite arithmetic examples for the BSD paper, including two rank-four controls."""

from fractions import Fraction
from math import gcd

if not __debug__:
    raise SystemExit("Refuse optimized Python: all checks must remain active.")


def main() -> None:
    print("Which multiplier first sends every class to zero?")
    from itertools import product
    for row, expected in [((1, 4), (4, 2)), ((2, 2), (2, 4)),
                          ((4, 4), (4, 4)), ((4, 2, 2), (4, 8))]:
        classes = list(product(*(range(d) for d in row)))
        def killed(m):
            return sum(all((m*x) % d == 0 for x,d in zip(point, row)) for point in classes)
        least = next(m for m in range(1, len(classes)+1) if killed(m) == len(classes))
        assert (least, killed(2)) == expected
        print(f"  Diagonal {row}: {len(classes)} classes, multiplier {least}, "
              f"doubling kills {killed(2)}.")
    print("A real pairing on an exponent-two group gives 2B(x,y) = B(2x,y) = 0.")
    # Over the two-element field the last inference fails.
    for x, y, z in product(range(2), repeat=3):
        assert ((x+y)*z) % 2 == ((x*z) % 2 + (y*z) % 2) % 2
    assert (1*1) % 2 != 0
    print("Over the two-element field the product pairing can take the value one.")
    print("B4 compares 11a1 with the Honda coordinate. Run the companion for the actual coefficients.")
    print("Which axis distinguishes the controls in Theorem 8?")
    a4 = Fraction(68923, 100)
    for sign, expected in [(-1, "real"), (0, "coincident"), (1, "imaginary")]:
        a2 = Fraction(sign, 10**101)
        eta = -a2/a4
        # Evaluate at y=z². Negative y is the imaginary-axis reading.
        def polynomial(y):
            return y*(a4*y + a2)

        small, large = Fraction(1, 10**106), Fraction(1, 10**102)
        for y in (small, abs(eta), large):
            both = polynomial(y)*polynomial(-y)
            assert both == a4**2*y**2*(y**2-eta**2)
            if y > 0:
                assert (both < 0) == (y < abs(eta))
                assert (both == 0) == (y == abs(eta))
        assert polynomial(large) > 0 and polynomial(-large) > 0
        axis = "real" if polynomial(small) < 0 else "imaginary" if polynomial(-small) < 0 else "coincident"
        assert axis == expected and polynomial(eta) == 0
        print(f"  Quadratic sign {sign:+d}: both positive at x²=10⁻¹⁰². "
              f"At x²=10⁻¹⁰⁶: {axis}. 10^101 times the sum of squared roots is {2*eta*10**101}.")

    bound = 10**100
    radius = Fraction(1, bound)
    for center in (0, 1):
        for side in (-1, 1):
            boundary = Fraction(center*bound + side, bound)
            nearer = Fraction(center*(bound+1) + side, bound+1)
            assert abs(boundary-center) == radius and 0 < abs(nearer-center) < radius
    assert gcd(2**400, 3**300) == 1
    print("Within strict radius 10^-100 of 0 or 1, the first other rationals have denominator 10^100+1.")
    print("   If the same reduced denominator divides both 2^400 and 3^300, it must be 1.")
    print("WORKED RUN PASSED.")


if __name__ == "__main__":
    main()
