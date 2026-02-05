"""Tests for Ratio class."""

import pytest
from fractions import Fraction
from fracnum import ratio
from fracnum.ratio import Ratio


class TestRatioCreation:
    def test_from_ints(self):
        r = Ratio(4, 6)
        assert r.as_tuple == (2, 3)  # Auto-reduced

    def test_from_floats(self):
        r = Ratio(10.7e6, 455e3)
        assert r.as_tuple == (2140, 91)  # 10700000/455000 reduced

    def test_integer_ratio(self):
        r = Ratio(100, 10)
        assert r.as_tuple == (10, 1)

    def test_negative_numerator(self):
        r = Ratio(-4, 6)
        assert r.as_tuple == (-2, 3)

    def test_negative_denominator(self):
        r = Ratio(4, -6)
        assert r.as_tuple == (-2, 3)  # Sign in numerator

    def test_zero_denominator(self):
        with pytest.raises(ZeroDivisionError):
            Ratio(1, 0)

    def test_single_arg(self):
        r = Ratio(5)
        assert r.as_tuple == (5, 1)


class TestRatioProperties:
    def test_num_den(self):
        r = Ratio(10.7e6, 455e3)
        assert r.num.value == 2140
        assert r.den.value == 91

    def test_value(self):
        r = Ratio(4, 6)
        assert r.value == Fraction(2, 3)

    def test_factored_access(self):
        r = Ratio(10.7e6, 455e3)
        # 2140 = 2^2 * 5 * 107, 91 = 7 * 13
        assert r.num.factors == {2: 2, 5: 1, 107: 1}
        assert r.den.factors == {7: 1, 13: 1}


class TestRatioRepr:
    def test_fractional(self):
        r = Ratio(10.7e6, 455e3)
        assert repr(r) == "2140/91 = (2^2 * 5 * 107) / (7 * 13)"

    def test_integer_result(self):
        r = Ratio(100, 10)
        assert repr(r) == "10 = 2 * 5"

    def test_one(self):
        r = Ratio(5, 5)
        assert repr(r) == "1"

    def test_negative_fractional(self):
        r = Ratio(-10.7e6, 455e3)
        assert repr(r) == "-2140/91 = -(2^2 * 5 * 107) / (7 * 13)"


class TestRatioFloat:
    def test_float_conversion(self):
        r = Ratio(10.7e6, 455e3)
        # 2140/91 ≈ 23.516
        assert abs(float(r) - 23.516483516483517) < 1e-10

    def test_float_integer_ratio(self):
        r = Ratio(10, 1)
        assert float(r) == 10.0


class TestRatioArithmetic:
    def test_multiply_ratios(self):
        r1 = Ratio(10.7e6, 455e3)
        r2 = Ratio(455e3, 10e3)
        result = r1 * r2
        assert result.as_tuple == (1070, 1)

    def test_multiply_by_int(self):
        r = Ratio(1, 3)
        result = r * 6
        assert result.as_tuple == (2, 1)

    def test_rmul(self):
        r = Ratio(1, 3)
        result = 6 * r
        assert result.as_tuple == (2, 1)

    def test_divide_ratios(self):
        r1 = Ratio(10, 3)
        r2 = Ratio(5, 6)
        result = r1 / r2
        assert result.as_tuple == (4, 1)

    def test_divide_by_int(self):
        r = Ratio(10, 3)
        result = r / 2
        assert result.as_tuple == (5, 3)


class TestRatioComparison:
    def test_eq_ratio(self):
        assert Ratio(2, 4) == Ratio(1, 2)
        assert not (Ratio(1, 2) == Ratio(1, 3))

    def test_eq_fraction(self):
        assert Ratio(1, 2) == Fraction(1, 2)

    def test_eq_float(self):
        assert Ratio(1, 2) == 0.5

    def test_lt(self):
        assert Ratio(1, 3) < Ratio(1, 2)
        assert Ratio(10, 3) > Ratio(3, 1)

    def test_hash(self):
        # Equal ratios have same hash
        assert hash(Ratio(2, 4)) == hash(Ratio(1, 2))
        s = {Ratio(2, 4), Ratio(1, 2), Ratio(1, 3)}
        assert len(s) == 2


class TestRatioFunction:
    def test_ratio_function(self):
        r = ratio(10.7e6, 455e3)
        assert isinstance(r, Ratio)
        assert r.as_tuple == (2140, 91)
