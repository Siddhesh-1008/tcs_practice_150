# LeetCode 136 — Single Number

## Problem

Given a non-empty integer array `nums`, every element appears exactly twice except for one element that appears only once. Find and return the single element.

**Requirement:** Linear runtime and constant extra space.

## Approach: XOR (`^`)

Important XOR rules:

| Expression | Result |
|---|---:|
| `a ^ a` | `0` |
| `a ^ 0` | `a` |
| `a ^ b` | `b ^ a` |

Two equal numbers cancel each other because their XOR is `0`. XOR with `0` leaves the number unchanged. Since XOR is commutative and associative, the order does not matter.

So, XOR all array elements: every pair cancels, and the unique number remains.

## Python solution with comments

```python
class Solution:
    def singleNumber(self, nums: List[int]) -> int:

        # Start with 0 because XOR with 0 keeps a number unchanged.
        ans = 0

        # Visit every number in the array one by one.
        for i in nums:

            # XOR the current number with ans.
            # Numbers that appear twice will cancel each other out.
            ans = ans ^ i

        # Only the number that appears once remains.
        return ans
```

If running this outside LeetCode, add `from typing import List` at the top.

## Dry Run

**Input:**

```python
nums = [4, 1, 2, 1, 2]
```

| Step | Current `i` | Operation | `ans` |
|---:|---:|---|---:|
| Initial | — | `ans = 0` | 0 |
| 1 | 4 | `0 ^ 4` | 4 |
| 2 | 1 | `4 ^ 1` | 5 |
| 3 | 2 | `5 ^ 2` | 7 |
| 4 | 1 | `7 ^ 1` | 6 |
| 5 | 2 | `6 ^ 2` | 4 |

**Output:** `4`

The two `1`s cancel, and the two `2`s cancel. The number `4` appears only once, so it remains.

## Complexity Analysis

- **Time Complexity: `O(n)`** — the array is traversed exactly once.
- **Extra Space Complexity: `O(1)`** — only one extra variable, `ans`, is used.

## Short version

```python
class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        ans = 0
        for i in nums:
            ans ^= i
        return ans
```

`ans ^= i` is shorthand for `ans = ans ^ i`.

## Key takeaway

When every number appears twice except one, XOR is useful:

```python
a ^ a == 0
a ^ 0 == a
```

This finds the unique number in one pass without a dictionary, set, or another array.
