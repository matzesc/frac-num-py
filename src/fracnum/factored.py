"""Factored class - represents an integer as its prime factors."""

from __future__ import annotations

from fractions import Fraction
from functools import total_ordering
from typing import Union

from .utils import prime_factorize, to_integer

@total_ordering
class Factored:
    """An integer represented as its prime factorization.

    >>> f = Factored(360)
    >>> f.value
    360
    >>> f.factors
    {2: 3, 3: 2, 5: 1}
    >>> print(f)
    2^3 * 3^2 * 5
    """

    __slots__ = ("_value", "_factors")

    def __init__(self, value: int | float | Fraction | dict[int, int]):
        """Create a Factored from an integer, float, Fraction, or factors dict."""
        if isinstance(value, dict):
            # Direct construction from factors
            self._factors = dict(value)
            self._value = 1
            for prime, exp in self._factors.items():
                self._value *= prime ** exp
        else:
            self._value = to_integer(value)
            self._factors = prime_factorize(self._value)

    @property
    def value(self) -> int:
        """The integer value."""
        return self._value

    @property
    def factors(self) -> dict[int, int]:
        """Prime factorization as {prime: exponent} dict."""
        return dict(self._factors)

    @property
    def primes(self) -> list[int]:
        """List of prime factors (sorted)."""
        return sorted(self._factors.keys())

    @property
    def as_list(self) -> list[int]:
        """Expanded list of prime factors."""
        result = []
        for prime in sorted(self._factors.keys()):
            result.extend([prime] * self._factors[prime])
        return result

    def __repr__(self) -> str:
        """String representation with ^ for exponents."""
        return self.ascii()

    def ascii(self) -> str:
        """ASCII representation using ^ for exponents."""
        if self._value == 1:
            return "1"

        parts = []
        for prime in sorted(self._factors.keys()):
            exp = self._factors[prime]
            if exp == 1:
                parts.append(str(prime))
            else:
                parts.append(f"{prime}^{exp}")
        return " * ".join(parts)

    def __mul__(self, other: Union[Factored, int]) -> Factored:
        """Multiply two Factored values, preserving factorization."""
        if isinstance(other, int):
            other = Factored(other)
        if not isinstance(other, Factored):
            return NotImplemented

        # Combine factors
        combined = dict(self._factors)
        for prime, exp in other._factors.items():
            combined[prime] = combined.get(prime, 0) + exp
        return Factored(combined)

    def __rmul__(self, other: int) -> Factored:
        """Support int * Factored."""
        return self.__mul__(other)

    def __floordiv__(self, other: Union[Factored, int]) -> Factored:
        """Divide, returning a Factored result."""
        if isinstance(other, int):
            other = Factored(other)
        if not isinstance(other, Factored):
            return NotImplemented

        # Subtract exponents
        result = dict(self._factors)
        for prime, exp in other._factors.items():
            current = result.get(prime, 0)
            new_exp = current - exp
            if new_exp < 0:
                raise ValueError(f"Cannot divide: {self.value} is not divisible by {other.value}")
            elif new_exp == 0:
                result.pop(prime, None)
            else:
                result[prime] = new_exp
        return Factored(result)

    def __eq__(self, other: object) -> bool:
        """Compare by value."""
        if isinstance(other, Factored):
            return self._value == other._value
        if isinstance(other, int):
            return self._value == other
        return NotImplemented

    def __lt__(self, other: Union[Factored, int]) -> bool:
        """Compare by value."""
        if isinstance(other, Factored):
            return self._value < other._value
        if isinstance(other, int):
            return self._value < other
        return NotImplemented

    def __hash__(self) -> int:
        return hash(self._value)

    def __int__(self) -> int:
        return self._value
