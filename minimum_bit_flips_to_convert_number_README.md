# Minimum Bit Flips to Convert Number — LeetCode 377

## 1. Problem statement

Given two integers `start` and `goal`, find the minimum number of bit flips needed to change `start` into `goal`.

A bit flip means changing:
- `0` to `1`, or
- `1` to `0`.

A bit that is already the same in both numbers does not need to be flipped.

## 2. Key idea: XOR (`^`)

XOR compares corresponding binary bits:

| First bit | Second bit | XOR result |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

- XOR gives `0` when the bits are the same.
- XOR gives `1` when the bits are different.

Therefore, `start ^ goal` produces a number whose set bits show exactly which positions need to be flipped. Count those set bits to get the minimum flips.

## 3. Python solution with detailed comments

```python
class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:

        ans = start ^ goal
        # XOR compares the binary bits of start and goal.
        # If two bits are different, XOR gives 1.
        # If two bits are the same, XOR gives 0.
        # So ans has a 1 at every position where a flip is needed.

        count = 0
        # Stores the total number of bit flips required.
        # Initially, no bits have been counted.

        while ans > 0:
            # Keep checking bits until ans becomes 0.

            rem = ans % 2
            # Get the last binary digit of ans.
            # The remainder after division by 2 is either 0 or 1.

            if rem == 1:
                count += 1
                # A remainder of 1 means this position needs a flip.
                # Increase the flip count by 1.

            ans = ans // 2
            # Integer division by 2 removes the last binary digit.
            # Continue with the remaining bits.

        return count
        # Return the total number of positions where start and goal differ.
```

## 4. Dry run: Example 1

Input:
- `start = 10`
- `goal = 7`

Convert both numbers to binary:
- `10` = `1010`
- `7` = `0111` (write a leading zero to make both representations the same length)

XOR:

```text
  1010
^ 0111
------
  1101
```

`1101` has three set bits, so three flips are required.

Now count the set bits in `ans = 1101` (decimal 13):

| Step | Current `ans` | `ans % 2` | count after check | New `ans = ans // 2` |
|---:|---:|---:|---:|---:|
| Start | 13 | — | 0 | — |
| 1 | 13 | 1 | 1 | 6 |
| 2 | 6 | 0 | 1 | 3 |
| 3 | 3 | 1 | 2 | 1 |
| 4 | 1 | 1 | 3 | 0 |

**Output: `3`**

## 5. Dry run: Example 2

Input:
- `start = 3` -> binary `011`
- `goal = 4` -> binary `100`

XOR:

```text
  011
^ 100
-----
  111
```

The XOR result `111` contains three set bits.

**Output: `3`**

## 6. Why is this the minimum number of flips?

Every position where the two numbers differ must be flipped at least once. A position where they are already equal needs no flip. XOR marks exactly the differing positions with `1`, so counting those `1`s gives the minimum possible number of flips.

## 7. Important Python operators

| Code | Meaning |
|---|---|
| `start ^ goal` | XOR: marks positions where bits differ |
| `ans % 2` | Gets the last binary digit |
| `ans // 2` | Removes the last binary digit |
| `count += 1` | Increases the flip count by one |

## 8. Complexity

Let `M = max(start, goal)`.

- **Time Complexity: O(log M)** — XOR is constant-time for fixed-width integers, and the loop processes the binary digits of the XOR result. For non-negative inputs, this is O(log M).
- **Space Complexity: O(1)** — only a fixed number of variables are used.

## 9. Short Python shortcut

Python also provides `int.bit_count()` to count the set bits:

```python
class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
        return (start ^ goal).bit_count()
```

This shortcut uses the same XOR idea. The longer solution above is useful for learning how to count set bits manually.

## 10. Quick revision

1. Calculate `ans = start ^ goal`.
2. XOR gives `1` wherever the two binary numbers differ.
3. Count the `1`s in `ans`.
4. The count is the minimum number of bit flips.
