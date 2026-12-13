# Decimal to Binary Conversion (GFG)

## 1. Problem statement

Given a decimal number `n`, convert it into its binary representation.

Example:
- Input: `n = 13`
- Output: `"1101"`

Binary numbers use only two digits: `0` and `1`.

## 2. Python solution with detailed comments

```python
class Solution:
    def decToBinary(self, n):
        ans = ""  # Empty string to store/build the final binary answer.

        # Keep dividing n by 2 until the quotient becomes 0.
        while n > 0:

            rem = n % 2
            # % gives the remainder after division.
            # When dividing by 2, the remainder is always either 0 or 1.

            ans = str(rem) + ans
            # Convert the remainder to a string because ans is a string.
            # Add the new digit to the LEFT side of ans.
            # We do this because remainders are found from right to left,
            # but a binary number is written from left to right.

            n = n // 2
            # // gives the integer quotient (without decimal places).
            # Update n so that it becomes smaller in the next iteration.

        return ans
        # When n becomes 0, all binary digits have been collected.
        # Return the completed binary string.
```

## 3. Dry run: Convert decimal 13 to binary

| Step | Current n | n % 2 (remainder) | ans after adding remainder | New n = n // 2 |
|---:|---:|---:|---:|---:|
| 1 | 13 | 1 | "1" | 6 |
| 2 | 6 | 0 | "01" | 3 |
| 3 | 3 | 1 | "101" | 1 |
| 4 | 1 | 1 | "1101" | 0 |

The loop stops because n is now 0.

**Final answer: "1101"**

Read the remainders from bottom to top: 1, 1, 0, 1.

Therefore, decimal 13 = binary 1101.

## 4. Why do we add the remainder at the beginning?

For 13, the remainders are found in this order: 1, then 0, then 1, then 1.

This is the reverse of the order in which we write the binary number. So this line:

```python
ans = str(rem) + ans
```

places every new remainder at the beginning.

For example:
- First remainder 1 -> ans = "1"
- Next remainder 0 -> ans = "01"
- Next remainder 1 -> ans = "101"
- Last remainder 1 -> ans = "1101"

If we used `ans = ans + str(rem)`, the result would be "1011", which is the wrong order for 13.

## 5. Important Python operators

| Operator | Meaning | Example |
|---|---|---|
| `%` | Remainder | `13 % 2 = 1` |
| `//` | Integer division | `13 // 2 = 6` |
| `str()` | Converts a value to a string | `str(1) = "1"` |
| `+` with strings | Joins strings | `"1" + "0" = "10"` |

## 6. More examples

| Decimal input | Binary output |
|---:|---:|
| 2 | "10" |
| 5 | "101" |
| 8 | "1000" |
| 10 | "1010" |
| 13 | "1101" |

Note: This exact code returns an empty string for n = 0. If the platform includes zero as an input, add this before the while loop:

```python
if n == 0:
    return "0"
```

## 7. Complexity

- **Time Complexity: O(log n)** — repeatedly dividing by 2 reduces the number; the number of iterations is proportional to the number of binary digits.
- **Space Complexity: O(log n)** — the answer string stores the binary digits.

## 8. Quick revision

Remember these three steps:

1. `rem = n % 2` -> get the remainder (0 or 1).
2. `ans = str(rem) + ans` -> add the new binary digit at the beginning.
3. `n = n // 2` -> divide n by 2 and continue.

The loop ends when n becomes 0.
