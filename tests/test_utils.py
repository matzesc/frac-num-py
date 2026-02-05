"""Tests for utils module."""

import pytest
from fracnum.utils import prime_factorize, to_integer, gcd, lcm


class TestPrimeFactorize:
    def test_small_numbers(self):
        assert prime_factorize(2) == {2: 1}
        assert prime_factorize(4) == {2: 2}
        assert prime_factorize(6) == {2: 1, 3: 1}
        assert prime_factorize(12) == {2: 2, 3: 1}

    def test_one(self):
        assert prime_factorize(1) == {}

    def test_prime(self):
        assert prime_factorize(97) == {97: 1}
        assert prime_factorize(101) == {101: 1}

    def test_large_composite(self):
        # 360 = 2^3 * 3^2 * 5
        assert prime_factorize(360) == {2: 3, 3: 2, 5: 1}

    def test_power_of_two(self):
        assert prime_factorize(256) == {2: 8}

    def test_large_number(self):
        # 10700000 = 2^5 * 5^5 * 107
        assert prime_factorize(10700000) == {2: 5, 5: 5, 107: 1}

    def test_invalid(self):
        with pytest.raises(ValueError):
            prime_factorize(0)
        with pytest.raises(ValueError):
            prime_factorize(-5)


class TestToInteger:
    def test_int(self):
        assert to_integer(42) == 42

    def test_float_whole(self):
        assert to_integer(10.7e6) == 10700000
        assert to_integer(455e3) == 455000

    def test_float_not_whole(self):
        with pytest.raises(ValueError):
            to_integer(3.14)


class TestGcd:
    def test_simple(self):
        result = gcd(12, 8)
        assert result.value == 4

    def test_coprime(self):
        result = gcd(7, 11)
        assert result.value == 1

    def test_float_input(self):
        # gcd(10.7e6, 455e3) = gcd(10700000, 455000) = 5000
        result = gcd(10.7e6, 455e3)
        assert result.value == 5000

    def test_returns_factored(self):
        result = gcd(100, 60)
        assert result.value == 20
        assert result.factors == {2: 2, 5: 1}


class TestLcm:
    def test_simple(self):
        result = lcm(4, 6)
        assert result.value == 12

    def test_coprime(self):
        result = lcm(7, 11)
        assert result.value == 77

    def test_float_input(self):
        # lcm(48e3, 44.1e3) = lcm(48000, 44100) = 7056000
        result = lcm(48e3, 44.1e3)
        assert result.value == 7056000

    def test_returns_factored(self):
        result = lcm(12, 18)
        assert result.value == 36
        assert result.factors == {2: 2, 3: 2}
