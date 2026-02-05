"""Utility functions for prime factorization, GCD, and LCM."""

from __future__ import annotations

from fractions import Fraction
from math import gcd as math_gcd
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .factored import Factored


def prime_factorize(n: int) -> dict[int, int]:
    """Return prime factorization of n as {prime: exponent} dict.

    Uses trial division - simple and efficient for typical values.
    """
    if n < 1:
        raise ValueError("Cannot factorize numbers less than 1")
    if n == 1:
        return {}

    factors: dict[int, int] = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors[d] = factors.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        factors[n] = factors.get(n, 0) + 1
    return factors


def to_integer(value: int | float | Fraction) -> int:
    """Convert a numeric value to an exact integer.

    Floats like 10.7e6 are first converted to Fraction for exactness,
    then to integer if the denominator is 1.
    """
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        value = Fraction(value).limit_denominator()
    if isinstance(value, Fraction):
        if value.denominator != 1:
            raise ValueError(f"Cannot convert {value} to integer (has denominator {value.denominator})")
        return value.numerator
    raise TypeError(f"Cannot convert {type(value).__name__} to integer")


def gcd(a: int | float, b: int | float) -> Factored:
    """Return GCD of two numbers as a Factored object."""
    from .factored import Factored

    int_a = to_integer(a)
    int_b = to_integer(b)
    result = math_gcd(int_a, int_b)
    return Factored(result)


def lcm(a: int | float, b: int | float) -> Factored:
    """Return LCM of two numbers as a Factored object."""
    from .factored import Factored

    int_a = to_integer(a)
    int_b = to_integer(b)
    result = (int_a * int_b) // math_gcd(int_a, int_b)
    return Factored(result)
