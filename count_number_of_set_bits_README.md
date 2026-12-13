# Count the Number of Set Bits

## Problem
Given an integer `n`, count the number of `1` bits in its binary representation. A set bit means a binary digit equal to `1`.

Examples:
- `n = 5`, binary `101` -> output `2`
- `n = 15`, binary `1111` -> output `4`

## Python solution with detailed comments

```python
class Solution:
    def countSetBits(self, n):

        count = 0
        # Stores the number of set bits (1s) found so far.
        # Initially, we have not checked any bits, so count is 0.

        while n > 0:
            # Repeat while n is greater than 0.
            # Each division by 2 removes the last binary digit,
            # so eventually n becomes 0 and the loop stops.

            rem = n % 2
            # % gives the remainder after dividing n by 2.
            # The remainder is always 0 or 1.
            # It tells us the last digit of n's binary representation.

            if rem == 1:
                # If remainder is 1, we found a set bit.
                count += 1
                # Increase the number of set bits by 1.

            n = n // 2
            # // gives the integer quotient after division by 2.
            # Update n to continue checking the next binary digit
            # from right to left.

        return count
        # All binary digits have been checked. Return the total number of 1s.
```

## Dry run: Example 1 (n = 5)

Binary representation of 5 is `101`.

| Step | Current n | n % 2 (remainder) | Is it 1? | count | New n = n // 2 |
|---:|---:|---:|---|---:|---:|
| Start | 5 | — | — | 0 | — |
| 1 | 5 | 1 | Yes | 1 | 2 |
| 2 | 2 | 0 | No | 1 | 1 |
| 3 | 1 | 1 | Yes | 2 | 0 |

The loop stops when n becomes 0.

**Output: 2** — binary `101` contains two 1s.

## Dry run: Example 2 (n = 15)

Binary representation of 15 is `1111`.

| Step | Current n | Remainder (`n % 2`) | count |
|---:|---:|---:|---:|
| Start | 15 | — | 0 |
| 1 | 15 | 1 | 1 |
| 2 | 7 | 1 | 2 |
| 3 | 3 | 1 | 3 |
| 4 | 1 | 1 | 4 |

**Output: 4** — binary `1111` contains four 1s.

## Why does this work?

When we divide a number by 2:
- `n % 2` gives the last binary digit (0 or 1).
- `n // 2` removes that last binary digit from the number we still need to check.

For `n = 5`:
- `5 % 2 = 1`, then `5 // 2 = 2`
- `2 % 2 = 0`, then `2 // 2 = 1`
- `1 % 2 = 1`, then `1 // 2 = 0`

We count each remainder that equals 1.

## Important Python operators

| Code | Meaning | Example |
|---|---|---|
| `n % 2` | Remainder after division by 2 | `5 % 2 = 1` |
| `n // 2` | Integer quotient | `5 // 2 = 2` |
| `count += 1` | Increase count by 1 | `1` becomes `2` |
| `while n > 0` | Repeat while n is positive | Stops when n is 0 |

## Complexity

- **Time Complexity: O(log n)** — n is divided by 2 in every iteration. The number of iterations is proportional to the number of binary digits.
- **Space Complexity: O(1)** — only a fixed number of variables (`count` and `rem`) are used.

## Quick revision

1. Start with `count = 0`.
2. Find `rem = n % 2` to get the last binary digit.
3. If `rem == 1`, increase `count`.
4. Update `n = n // 2`.
5. Repeat until n becomes 0.
6. Return `count`.

**Remember:** A set bit is simply a `1` in the binary representation.
