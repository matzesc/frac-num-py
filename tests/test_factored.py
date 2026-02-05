"""Tests for Factored class."""

import pytest
from fracnum import factor
from fracnum.factored import Factored


class TestFactoredCreation:
    def test_from_int(self):
        f = Factored(360)
        assert f.value == 360
        assert f.factors == {2: 3, 3: 2, 5: 1}

    def test_from_float(self):
        f = Factored(10.7e6)
        assert f.value == 10700000

    def test_from_dict(self):
        f = Factored({2: 3, 5: 2})
        assert f.value == 200

    def test_one(self):
        f = Factored(1)
        assert f.value == 1
        assert f.factors == {}

    def test_prime(self):
        f = Factored(97)
        assert f.value == 97
        assert f.factors == {97: 1}


class TestFactoredProperties:
    def test_primes(self):
        f = Factored(360)
        assert f.primes == [2, 3, 5]

    def test_as_list(self):
        f = Factored(360)
        assert f.as_list == [2, 2, 2, 3, 3, 5]

    def test_primes_empty_for_one(self):
        f = Factored(1)
        assert f.primes == []
        assert f.as_list == []


class TestFactoredRepr:
    def test_unicode_repr(self):
        f = Factored(360)
        assert repr(f) == "2^3 * 3^2 * 5"

    def test_unicode_single_exponent(self):
        f = Factored(30)
        assert repr(f) == "2 * 3 * 5"

    def test_one_repr(self):
        assert repr(Factored(1)) == "1"

    def test_prime_repr(self):
        assert repr(Factored(97)) == "97"

    def test_ascii(self):
        f = Factored(360)
        assert f.ascii() == "2^3 * 3^2 * 5"

    def test_ascii_one(self):
        assert Factored(1).ascii() == "1"


class TestFactoredArithmetic:
    def test_multiply_factored(self):
        result = Factored(12) * Factored(10)
        assert result.value == 120
        assert result.factors == {2: 3, 3: 1, 5: 1}

    def test_multiply_int(self):
        result = Factored(12) * 10
        assert result.value == 120

    def test_rmul(self):
        result = 10 * Factored(12)
        assert result.value == 120

    def test_floordiv(self):
        result = Factored(100) // Factored(5)
        assert result.value == 20
        assert result.factors == {2: 2, 5: 1}

    def test_floordiv_int(self):
        result = Factored(100) // 5
        assert result.value == 20

    def test_floordiv_not_divisible(self):
        with pytest.raises(ValueError):
            Factored(10) // Factored(7)


class TestFactoredComparison:
    def test_eq_factored(self):
        assert Factored(12) == Factored(12)
        assert not (Factored(12) == Factored(13))

    def test_eq_int(self):
        assert Factored(12) == 12
        assert not (Factored(12) == 13)

    def test_lt(self):
        assert Factored(10) < Factored(20)
        assert Factored(10) < 20

    def test_ordering(self):
        assert Factored(10) <= Factored(10)
        assert Factored(20) > Factored(10)
        assert Factored(20) >= Factored(20)

    def test_hash(self):
        # Can be used in sets/dicts
        s = {Factored(12), Factored(12), Factored(24)}
        assert len(s) == 2


class TestFactorFunction:
    def test_factor_function(self):
        f = factor(360)
        assert f.value == 360
        assert isinstance(f, Factored)
