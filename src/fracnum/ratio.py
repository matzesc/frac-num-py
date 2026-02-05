"""Ratio class - a ratio of two Factored values, automatically reduced."""

from __future__ import annotations

from fractions import Fraction
from functools import total_ordering
from math import gcd as math_gcd
from typing import Union

from .factored import Factored
from .utils import to_integer


@total_ordering
class Ratio:
    """A ratio of two integers, stored as reduced Factored values.

    >>> r = Ratio(10.7e6, 455e3)
    >>> r.num
    Factored(2140)
    >>> r.den
    Factored(91)
    >>> print(r)
    2140/91 = (2^2 * 5 * 107) / (7 * 13)
    """

    __slots__ = ("_num", "_den", "_fraction")

    def __init__(self, numerator: int | float | Fraction, denominator: int | float | Fraction = 1):
        """Create a Ratio from two numbers, automatically reducing."""
        # Convert to integers
        num_int = to_integer(numerator)
        den_int = to_integer(denominator)

        if den_int == 0:
            raise ZeroDivisionError("Ratio denominator cannot be zero")

        # Handle negative values - put sign in numerator
        if den_int < 0:
            num_int = -num_int
            den_int = -den_int

        # Reduce the fraction
        g = math_gcd(abs(num_int), den_int)
        num_int //= g
        den_int //= g

        # Store as Factored (handle negative by storing sign separately)
        self._num = Factored(abs(num_int)) if num_int != 0 else Factored(1)
        self._den = Factored(den_int)
        self._fraction = Fraction(num_int, den_int)

    @property
    def num(self) -> Factored:
        """Numerator as a Factored object."""
        return self._num

    @property
    def den(self) -> Factored:
        """Denominator as a Factored object."""
        return self._den

    @property
    def value(self) -> Fraction:
        """Exact value as a Python Fraction."""
        return self._fraction

    @property
    def as_tuple(self) -> tuple[int, int]:
        """Return (numerator, denominator) tuple."""
        return (self._fraction.numerator, self._fraction.denominator)

    def __repr__(self) -> str:
        """Compact representation showing value and factorization."""
        num_val = self._fraction.numerator
        den_val = self._fraction.denominator

        if den_val == 1:
            # Integer result
            if num_val == 1 or num_val == 0 or num_val == -1:
                return str(num_val)
            sign = "-" if num_val < 0 else ""
            return f"{num_val} = {sign}{self._num}"

        # Fractional result
        num_factors = repr(self._num)
        den_factors = repr(self._den)
        sign = "-" if num_val < 0 else ""
        return f"{num_val}/{den_val} = {sign}({num_factors}) / ({den_factors})"

    def __float__(self) -> float:
        """Convert to float for quick decimal checks."""
        return float(self._fraction)

    def __mul__(self, other: Union[Ratio, int, float]) -> Ratio:
        """Multiply two ratios."""
        if isinstance(other, (int, float)):
            other = Ratio(other)
        if not isinstance(other, Ratio):
            return NotImplemented

        new_frac = self._fraction * other._fraction
        return Ratio(new_frac.numerator, new_frac.denominator)

    def __rmul__(self, other: int | float) -> Ratio:
        """Support scalar * Ratio."""
        return self.__mul__(other)

    def __truediv__(self, other: Union[Ratio, int, float]) -> Ratio:
        """Divide two ratios."""
        if isinstance(other, (int, float)):
            other = Ratio(other)
        if not isinstance(other, Ratio):
            return NotImplemented

        new_frac = self._fraction / other._fraction
        return Ratio(new_frac.numerator, new_frac.denominator)

    def __rtruediv__(self, other: int | float) -> Ratio:
        """Support scalar / Ratio."""
        return Ratio(other).__truediv__(self)

    def __eq__(self, other: object) -> bool:
        """Compare reduced values."""
        if isinstance(other, Ratio):
            return self._fraction == other._fraction
        if isinstance(other, (int, float, Fraction)):
            return self._fraction == other
        return NotImplemented

    def __lt__(self, other: Union[Ratio, int, float, Fraction]) -> bool:
        """Compare values."""
        if isinstance(other, Ratio):
            return self._fraction < other._fraction
        if isinstance(other, (int, float, Fraction)):
            return self._fraction < other
        return NotImplemented

    def __hash__(self) -> int:
        return hash(self._fraction)
