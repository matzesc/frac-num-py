"""Fractional number library with prime factorization.

Provides exact arithmetic for frequency ratios in PLL and filter design.

Example:
    >>> from fracnum import factor, ratio, gcd, lcm
    >>> factor(360)
    2^3 * 3^2 * 5
    >>> ratio(10.7e6, 455e3)
    2140/91 = (2^2 * 5 * 107) / (7 * 13)
    >>> gcd(10.7e6, 455e3)
    2^3 * 5^4
"""

from .factored import Factored
from .ratio import Ratio
from .utils import gcd, lcm


def factor(value: int | float) -> Factored:
    """Create a Factored object from an integer or float.

    >>> factor(360)
    2^3 * 3^2 * 5
    >>> factor(360).factors
    {2: 3, 3: 2, 5: 1}
    """
    return Factored(value)


def ratio(numerator: int | float, denominator: int | float = 1) -> Ratio:
    """Create a Ratio from two numbers, automatically reducing.

    >>> ratio(10.7e6, 455e3)
    2140/91 = (2^2 * 5 * 107) / (7 * 13)
    >>> float(ratio(10.7e6, 455e3))
    23.516483516483518
    """
    return Ratio(numerator, denominator)


__all__ = ["factor", "ratio", "gcd", "lcm", "Factored", "Ratio"]
