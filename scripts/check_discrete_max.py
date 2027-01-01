#!/usr/bin/env python3
"""Independent high-precision regression check for the source discrete maximum.

This is a numerical cross-check, not a proof. The analytical proof is recorded
in docs/FORMALIZATION_AUDIT_2027-01-01.md and still requires Lean formalisation.
"""
from decimal import Decimal, getcontext

getcontext().prec = 80


def defect(k: int, r: int) -> Decimal:
    h = Decimal(2 * k + 1)
    return (Decimal(k * k + r).sqrt() - Decimal(k)
            - Decimal(r) / h)


def main() -> None:
    for k in range(1, 100):
        values = [defect(k, r) for r in range(0, 2 * k + 1)]
        maximum = max(values)
        assert values[k] == maximum, (
            f"maximum mismatch at k={k}: argmax={values.index(maximum)}"
        )
        assert values[k + 1] < values[k], (
            f"candidate comparison mismatch at k={k}"
        )
    print("PASS: integer remainder maximum occurs at r=k for k=1..99 (covering integer inputs through 10000)")
    print("PASS: adjacent candidate delta(k+1)-delta(k) is negative")
    print("NOTE: numerical regression only; not a formal proof")


if __name__ == "__main__":
    main()
