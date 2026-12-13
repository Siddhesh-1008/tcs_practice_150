# Binary to Decimal Conversion

## 1. Problem statement

Given a binary number, convert it into its decimal representation.

Example:
- Input: `n = "1011"`
- Output: `11`

A binary number uses only `0` and `1`. Each position represents a power of 2, starting from the right with 2^0.

## 2. Python solution with detailed comments

```python
class Solution:
    def binaryToDecimal(self, n):
        n = str(n)
        # Convert n into a string so we can read its binary digits one by one.
        # This also works if the input is provided as an integer.

        result = 0
        # Stores the decimal value calculated so far.
        # Initially, the decimal value is 0.

        for digit in n:
            # Visit each binary digit from LEFT to RIGHT.

            result = result * 2
            # Move the value accumulated so far one binary place to the left.
            # Multiplying by 2 makes room for the next binary digit.

            result = result + int(digit)
            # Convert the current character ('0' or '1') into an integer,
            # then add it to the result.

        return result
        # After processing all binary digits, result contains the decimal value.
```

## 3. Dry run: Convert binary 1011 to decimal

| Step | Current digit | Calculation | Updated result |
|---:|---:|---|---:|
| Start | — | Initial value | 0 |
| 1 | 1 | 0 * 2 + 1 | 1 |
| 2 | 0 | 1 * 2 + 0 | 2 |
| 3 | 1 | 2 * 2 + 1 | 5 |
| 4 | 1 | 5 * 2 + 1 | 11 |

**Final answer: 11**

Therefore, binary `1011` = decimal `11`.

## 4. Why do we multiply result by 2?

Each new binary digit represents the next place value.

For binary `1011`, the place values from left to right are:

| Binary digit | 1 | 0 | 1 | 1 |
|---|---:|---:|---:|---:|
| Place value | 8 | 4 | 2 | 1 |
| Multiplication | 1 * 8 | 0 * 4 | 1 * 2 | 1 * 1 |

Add them:

`8 + 0 + 2 + 1 = 11`

The code performs the same calculation step by step using:

```python
result = result * 2
result = result + int(digit)
```

For example:
- Read `1`: result = 0 * 2 + 1 = 1
- Read `0`: result = 1 * 2 + 0 = 2
- Read `1`: result = 2 * 2 + 1 = 5
- Read `1`: result = 5 * 2 + 1 = 11

## 5. Important Python concepts

| Code | Meaning | Example |
|---|---|---|
| `str(n)` | Converts n into a string | `str(1011)` gives `"1011"` |
| `for digit in n` | Visits each character in the string | `1`, `0`, `1`, `1` |
| `int(digit)` | Converts a digit character into an integer | `int("1")` gives `1` |
| `result * 2` | Shifts the accumulated binary value one place left | `5 * 2 = 10` |
| `+` | Adds the current digit | `10 + 1 = 11` |

## 6. More examples

| Binary input | Decimal output |
|---:|---:|
| `"10"` | 2 |
| `"100"` | 4 |
| `"101"` | 5 |
| `"1011"` | 11 |
| `"1101"` | 13 |

## 7. Complexity

- **Time Complexity: O(k)** — each of the k binary digits is processed once.
- **Space Complexity: O(1)** auxiliary space — only a few variables are used, excluding the input string.

## 8. Quick revision

For every binary digit from left to right:

1. `result = result * 2` -> shift the current value one binary place.
2. `result = result + int(digit)` -> add the current binary digit.
3. After the loop, return `result`.

Remember: binary `1011` becomes decimal `11`.
