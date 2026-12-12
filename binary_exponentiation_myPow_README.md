# LeetCode 50 – Pow(x, n) | Binary Exponentiation

## Problem

Implement `myPow(x, n)` to calculate `x` raised to the power `n` (`x^n`).

- `x` is the base and can be a decimal number.
- `n` is the integer exponent.
- The solution must handle negative exponents too.

## Python Solution

```python
class Solution:
    def myPow(self, x: float, n: int) -> float:

        # Store the original exponent because n will change inside the loop
        m = n

        # If exponent is negative, convert it into positive
        # Example: -3 becomes 3
        if n < 0:
            n = -n

        # Initially answer is 1.0
        # Because any number raised to power 0 is 1
        ans = 1.0

        # Continue the loop until exponent becomes 0
        while n > 0:

            # Check whether exponent is ODD
            # If remainder is 1, exponent is odd
            if n % 2 == 1:

                # Multiply current answer with the base
                ans = ans * x

                # Reduce exponent by 1
                # Example: 5 becomes 4
                n = n - 1

            # If exponent is EVEN
            else:

                # Divide exponent by 2
                # Example: 4 becomes 2
                n = n // 2

                # Square the base
                # Example: 2 becomes 4, 4 becomes 16
                x = x * x

        # If original exponent was negative,
        # return reciprocal of the calculated answer
        # Example: 2^-2 = 1 / 4 = 0.25
        if m < 0:
            return 1.0 / ans

        # Return final answer for positive exponent
        return ans
```

## Core Logic: Binary Exponentiation

Binary Exponentiation (also called Fast Power) calculates powers efficiently by reducing the exponent instead of multiplying the base repeatedly.

There are two cases:

1. **Exponent is odd:** Multiply `ans` by the current base, then reduce `n` by 1.
2. **Exponent is even:** Square the base and divide `n` by 2.

When `n` becomes 0, the answer has been calculated.

For a negative original exponent, use the reciprocal:

\[
x^{-n} = \frac{1}{x^n}
\]

## Dry Run 1: `x = 2`, `n = 5`

Initial values: `m = 5`, `ans = 1`, `x = 2`, `n = 5`.

| Step | n | Condition | Operation | ans | x |
|---|---:|---|---|---:|---:|
| 1 | 5 | Odd | `ans = 1 * 2`, `n = 4` | 2 | 2 |
| 2 | 4 | Even | `n = 2`, `x = 2 * 2` | 2 | 4 |
| 3 | 2 | Even | `n = 1`, `x = 4 * 4` | 2 | 16 |
| 4 | 1 | Odd | `ans = 2 * 16`, `n = 0` | 32 | 16 |

The loop stops because `n = 0`.

**Output:** `32.0`

## Dry Run 2: Negative Exponent (`x = 2`, `n = -2`)

- Original exponent is stored: `m = -2`.
- Convert `n` to positive: `n = 2`.
- Calculate `2^2 = 4` using binary exponentiation.
- Since `m < 0`, return `1.0 / 4`.

**Output:** `0.25`

## Important Python Concepts

| Expression | Meaning |
|---|---|
| `n % 2 == 1` | Checks whether `n` is odd |
| `n // 2` | Integer division by 2 |
| `n = -n` | Changes a negative exponent to positive |
| `x * x` | Squares the current base |
| `1.0 / ans` | Calculates the reciprocal as a float |
| `while n > 0` | Repeats until the exponent becomes zero |

## Why do we store `m = n`?

The value of `n` is modified inside the loop. We still need to know whether the **original** exponent was negative. So, `m` stores the original value and is checked at the end.

## Edge Cases

| Input | Output | Explanation |
|---|---:|---|
| `x = 2, n = 0` | `1.0` | Any non-zero number to power 0 is 1 |
| `x = 2, n = 3` | `8.0` | Positive exponent |
| `x = 2, n = -2` | `0.25` | Reciprocal of 4 |
| `x = 2.1, n = 3` | `9.261` | Decimal base |

## Complexity Analysis

- **Time Complexity: `O(log |n|)`** — in the even case, the exponent is divided by 2, so the number of iterations grows logarithmically with the exponent.
- **Auxiliary Space Complexity: `O(1)`** — only a fixed number of variables are used; no additional data structure is created.

## Quick Revision

- `m = n` saves the original exponent.
- Negative exponent: convert `n` to positive for calculation.
- Odd `n`: multiply `ans` by `x`, then decrement `n`.
- Even `n`: square `x`, then halve `n`.
- Original exponent negative: return `1.0 / ans`.
- Binary Exponentiation runs in `O(log |n|)` time.
