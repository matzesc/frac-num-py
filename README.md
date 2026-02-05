# Fracnum User Guide

A Python library for exact frequency ratio calculations with prime factorization. Designed for PLL (Phase-Locked Loop) and filter design applications where floating-point errors are unacceptable.

## Table of Contents

1. [Quick Start](#quick-start)
2. [Basic Usage](#basic-usage)
3. [Working with Ratios](#working-with-ratios)
4. [Arithmetic Operations](#arithmetic-operations)
5. [Utility Functions](#utility-functions)
6. [API Reference](#api-reference)
7. [Real-World Examples](#real-world-examples)

---

## Quick Start

### Installation

```bash
# Clone the repository and install
uv sync
```

### Using the Python REPL

The easiest way to explore fracnum is interactively in the Python REPL:

```bash
# Start the REPL with fracnum available
uv run python
```

```python
>>> from fracnum import factor, ratio, gcd, lcm
>>> factor(360)
2^3 * 3^2 * 5
>>> ratio(10.7e6, 455e3)
2140/91 = (2^2 * 5 * 107) / (7 * 13)
```

You can also run a script:

```bash
uv run python my_script.py
```

### Your First Calculation

```python
from fracnum import factor, ratio

# Get the prime factorization of a number
f = factor(360)
print(f)           # 2^3 * 3^2 * 5
print(f.value)     # 360

# Calculate a frequency ratio
r = ratio(10.7e6, 455e3)
print(r)           # 2140/91 = (2^2 * 5 * 107) / (7 * 13)
print(float(r))    # 23.516483516483516
```

---

## Basic Usage

### Creating Factored Numbers

The `Factored` class represents an integer as its prime factorization. Use the `factor()` function to create one:

```python
from fracnum import factor, Factored

# From an integer
f = factor(360)

# From a float (converted to integer)
f = factor(1000.0)

# Directly using the class
f = Factored(360)

# From a dictionary of prime factors
f = Factored({2: 3, 3: 2, 5: 1})  # 2^3 * 3^2 * 5 = 360
```

### Accessing Factored Properties

```python
f = factor(360)

f.value      # 360 - the integer value
f.factors    # {2: 3, 3: 2, 5: 1} - prime factorization dict
f.primes     # [2, 3, 5] - sorted list of prime factors
f.as_list    # [2, 2, 2, 3, 3, 5] - expanded list with repetition
```

### String Representation

```python
f = factor(360)

print(f)         # 2^3 * 3^2 * 5
print(f.ascii()) # 2^3 * 3^2 * 5
print(repr(f))   # 2^3 * 3^2 * 5
```

---

## Working with Ratios

### Creating Ratios

The `Ratio` class represents a fraction of two integers, automatically reduced to lowest terms:

```python
from fracnum import ratio, Ratio

# From two integers
r = ratio(4, 6)      # Auto-reduced to 2/3

# From floats (converted precisely)
r = ratio(10.7e6, 455e3)

# Single value (denominator defaults to 1)
r = ratio(42)        # 42/1

# Directly using the class
r = Ratio(10, 15)    # Auto-reduced to 2/3
```

### Automatic Reduction

Ratios are always stored in their reduced form:

```python
r = ratio(100, 250)
print(r.as_tuple)    # (2, 5) - reduced from 100/250
print(r.num.value)   # 2
print(r.den.value)   # 5
```

### Accessing Ratio Properties

```python
r = ratio(10.7e6, 455e3)  # 2140/91

r.num          # Factored(2140) - numerator as Factored
r.den          # Factored(91) - denominator as Factored
r.as_tuple     # (2140, 91) - as (int, int) tuple
r.value        # Fraction(2140, 91) - exact value
float(r)       # 23.516483516483516 - floating point approximation

# Access the factorization
r.num.factors  # {2: 2, 5: 1, 107: 1}
r.den.factors  # {7: 1, 13: 1}
```

### String Representation

```python
r = ratio(10.7e6, 455e3)
print(r)  # 2140/91 = (2^2 * 5 * 107) / (7 * 13)
```

### Handling Negative Values

The sign is always stored in the numerator:

```python
r = ratio(-4, 6)     # -2/3
r.num.value          # -2 (negative in numerator)
r.den.value          # 3 (always positive)

r = ratio(4, -6)     # Also becomes -2/3
```

---

## Arithmetic Operations

### Factored Arithmetic

```python
from fracnum import factor

a = factor(12)   # 2^2 * 3
b = factor(10)   # 2 * 5

# Multiplication - combines prime factors
c = a * b        # 2^3 * 3 * 5 = 120

# Integer division - subtracts exponents
d = factor(100) // factor(5)  # 2^2 * 5 = 20

# Mixing with plain integers
e = factor(12) * 5   # 2^2 * 3 * 5 = 60
f = 5 * factor(12)   # Same result
```

**Note:** Division that would result in a non-integer raises `ValueError`:

```python
factor(10) // factor(3)  # ValueError: Division would result in non-integer
```

### Ratio Arithmetic

```python
from fracnum import ratio

a = ratio(1, 3)
b = ratio(2, 5)

# Multiplication
c = a * b            # 2/15

# Division
d = a / b            # 5/6

# With integers and floats
e = ratio(1, 3) * 6  # 2/1
f = ratio(10, 3) / 2 # 5/3

# Division by ratio
g = 6 / ratio(2, 3)  # 9/1
```

### Comparison and Hashing

Both `Factored` and `Ratio` support full comparison operations and can be used in sets and dictionaries:

```python
from fracnum import factor, ratio

# Factored comparisons
factor(12) == factor(12)     # True
factor(12) < factor(15)      # True
factor(12) >= factor(10)     # True

# Ratio comparisons (by reduced value)
ratio(2, 4) == ratio(1, 2)   # True (same reduced form)
ratio(1, 3) < ratio(1, 2)    # True

# Use in sets
s = {factor(12), factor(15), factor(12)}  # {Factored(12), Factored(15)}

# Use as dict keys
d = {ratio(1, 2): "half", ratio(1, 4): "quarter"}
```

---

## Utility Functions

### GCD (Greatest Common Divisor)

Returns the GCD as a `Factored` object:

```python
from fracnum import gcd

g = gcd(48, 18)
print(g)           # 2 * 3 = 6
print(g.value)     # 6
print(g.factors)   # {2: 1, 3: 1}

# Works with floats
g = gcd(10.7e6, 455e3)
print(g.value)     # 5000
```

### LCM (Least Common Multiple)

Returns the LCM as a `Factored` object:

```python
from fracnum import lcm

l = lcm(48, 18)
print(l)           # 2^4 * 3^2 = 144
print(l.value)     # 144

# Works with floats
l = lcm(48e3, 44.1e3)
print(l.value)     # 7056000
```

---

## API Reference

### Functions

| Function | Parameters | Returns | Description |
|----------|------------|---------|-------------|
| `factor(value)` | `int \| float` | `Factored` | Create a Factored object |
| `ratio(num, den=1)` | `int \| float, int \| float` | `Ratio` | Create a Ratio object |
| `gcd(a, b)` | `int \| float, int \| float` | `Factored` | Greatest common divisor |
| `lcm(a, b)` | `int \| float, int \| float` | `Factored` | Least common multiple |

### Factored Class

| Property/Method | Type | Description |
|-----------------|------|-------------|
| `.value` | `int` | The integer value |
| `.factors` | `dict[int, int]` | Prime factorization `{prime: exponent}` |
| `.primes` | `list[int]` | Sorted list of prime factors |
| `.as_list` | `list[int]` | Expanded list of prime factors |
| `.ascii()` | `str` | ASCII representation (`2^3 * 5`) |
| `*` | `Factored` | Multiply two Factored values |
| `//` | `Factored` | Integer division |
| `int()` | `int` | Convert to integer |

### Ratio Class

| Property/Method | Type | Description |
|-----------------|------|-------------|
| `.num` | `Factored` | Numerator as Factored |
| `.den` | `Factored` | Denominator as Factored |
| `.as_tuple` | `tuple[int, int]` | (numerator, denominator) |
| `.value` | `Fraction` | Exact value as Python Fraction |
| `*` | `Ratio` | Multiply ratios |
| `/` | `Ratio` | Divide ratios |
| `float()` | `float` | Convert to float |

---

## Real-World Examples

### PLL Frequency Ratio Calculation

Calculate the exact divider ratio for a PLL generating 10.7 MHz from a 455 kHz reference:

```python
from fracnum import ratio, gcd

# Target and reference frequencies
f_target = 10.7e6    # 10.7 MHz
f_ref = 455e3        # 455 kHz

# Calculate the exact ratio
r = ratio(f_target, f_ref)
print(f"Divider ratio: {r.as_tuple}")
# Output: Divider ratio: (2140, 91)

print(f"Numerator factors: {r.num.factors}")
# Output: Numerator factors: {2: 2, 5: 1, 107: 1}

print(f"Denominator factors: {r.den.factors}")
# Output: Denominator factors: {7: 1, 13: 1}

# Find the step frequency (GCD)
step = gcd(f_target, f_ref)
print(f"Frequency step: {step.value} Hz")
# Output: Frequency step: 5000 Hz
```

### Finding Common Clock Rates

Find a common clock rate for 48 kHz and 44.1 kHz audio:

```python
from fracnum import lcm, gcd, ratio

f1 = 48e3    # 48 kHz
f2 = 44.1e3  # 44.1 kHz

# LCM gives the lowest frequency that both can divide into evenly
common = lcm(f1, f2)
print(f"Common rate: {common.value} Hz")
# Output: Common rate: 7056000 Hz

print(f"Factorization: {common}")
# Output: Factorization: 2^5 * 3^2 * 5^3 * 7^2

# Calculate dividers
div1 = ratio(common.value, f1)
div2 = ratio(common.value, f2)
print(f"48 kHz divider: {div1.as_tuple[0]}")   # 147
print(f"44.1 kHz divider: {div2.as_tuple[0]}") # 160
```

### Filter Coefficient Scaling

Scale filter coefficients to integers while maintaining their ratios:

```python
from fracnum import ratio, lcm

# Original coefficients as ratios
coeffs = [
    ratio(1, 4),
    ratio(1, 2),
    ratio(3, 8),
]

# Find LCM of all denominators to get scaling factor
scale = 1
for c in coeffs:
    scale = lcm(scale, c.den.value).value

print(f"Scale factor: {scale}")
# Output: Scale factor: 8

# Scale all coefficients to integers
scaled = [c.num.value * (scale // c.den.value) for c in coeffs]
print(f"Scaled coefficients: {scaled}")
# Output: Scaled coefficients: [2, 4, 3]
```

### Verifying Frequency Synthesis

Verify that a synthesized frequency is exactly achievable:

```python
from fracnum import ratio

# VCO at 100 MHz, want to generate exactly 12.288 MHz
vco = 100e6
target = 12.288e6

r = ratio(target, vco)
print(f"Required ratio: {r}")
# Shows the exact fractional divider needed

# Check if it's a "nice" ratio (small numbers)
num, den = r.as_tuple
print(f"N/M = {num}/{den}")
print(f"Numerator primes: {r.num.primes}")
print(f"Denominator primes: {r.den.primes}")
```

---

## Design Notes

### Why Prime Factorization?

Storing numbers as their prime factorization provides several benefits:

1. **Exact arithmetic**: Multiplication and division are exact operations on exponents
2. **Automatic reduction**: GCD computation is trivial with factored representations
3. **Insight**: See which primes compose your frequencies and ratios
4. **Precision**: No floating-point rounding errors

### Limitations

- **Performance**: Prime factorization is computationally expensive for very large primes
- **Integer only**: The `Factored` class only represents positive integers
- **Division**: Only exact integer division is supported for `Factored`

### Float Handling

When you pass a float (like `10.7e6`), the library:

1. Converts it to a Python `Fraction` using `limit_denominator()`
2. Verifies the result is an exact integer
3. Factorizes the integer value

This preserves precision for values that are meant to be integers but are expressed as floats.
