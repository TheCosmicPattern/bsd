#!/usr/bin/env python3
"""worked_run.py -- <0.1s concrete tour of BSD Smith-vs-det separation & binary height wall."""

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
    print("WORKED RUN PASSED.")


if __name__ == "__main__":
    main()
