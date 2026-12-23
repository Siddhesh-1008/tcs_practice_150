# LeetCode 268 — Missing Number (XOR Approach)

## Problem
Given `n` distinct numbers in the range `[0, n]`, return the one missing number.

Example:
```python
nums = [3, 0, 1]
# Output: 2
```

## XOR Rules
Python uses `^` for bitwise XOR.

```python
5 ^ 5  # 0: same values cancel
5 ^ 0  # 5: XOR with zero keeps the value
```

XOR is commutative and associative, so the order of XOR operations can be rearranged.

## Main Idea
1. XOR every expected number from `0` through `n`.
2. XOR every number in the given array.
3. Every number present in both groups cancels because `x ^ x = 0`.
4. Only the missing number remains.

## Python Code with Detailed Comments
```python
class Solution:
    def missingNumber(self, nums: list[int]) -> int:

        # Find the array length.
        # For nums = [3, 0, 1], n = 3.
        # The complete expected range is 0, 1, 2, 3.
        n = len(nums)

        # Start with 0.
        # XOR with 0 does not change a number.
        ans = 0

        # First loop: XOR all numbers in the complete expected range.
        # range(n + 1) gives 0, 1, ..., n.
        for i in range(n + 1):

            # XOR the current expected number into ans.
            ans = ans ^ i

        # Second loop: XOR all numbers actually present in the array.
        for num in nums:

            # Values found in both groups cancel out:
            # x ^ x = 0.
            ans = ans ^ num

        # All present values have cancelled.
        # The missing value is the only one left.
        return ans
```

## Dry Run
Input: `nums = [3, 0, 1]`

### First loop: expected numbers 0, 1, 2, 3

| `i` | Operation | `ans` |
|---:|---|---:|
| Start | — | 0 |
| 0 | `0 ^ 0` | 0 |
| 1 | `0 ^ 1` | 1 |
| 2 | `1 ^ 2` | 3 |
| 3 | `3 ^ 3` | 0 |

After the first loop, `ans = 0`.

### Second loop: actual array values 3, 0, 1

| `num` | Operation | `ans` |
|---:|---|---:|
| 3 | `0 ^ 3` | 3 |
| 0 | `3 ^ 0` | 3 |
| 1 | `3 ^ 1` | 2 |

**Output: `2`**

### Why does it work?
The combined XOR is:

```python
0 ^ 1 ^ 2 ^ 3 ^ 3 ^ 0 ^ 1
```

Rearrange matching values together:

```python
(0 ^ 0) ^ (1 ^ 1) ^ (3 ^ 3) ^ 2
```

Each matching pair becomes `0`, leaving `2`.

## Complexity
- **Time:** O(n) — one loop runs `n + 1` times and another runs `n` times.
- **Auxiliary space:** O(1) — only a fixed number of variables.

## Important Notes
- `^` means XOR, not exponentiation. Python exponentiation uses `**`.
- `range(n + 1)` includes `n`; Python excludes the stop value, so we add 1.
- The method relies on the problem guarantee that all values are distinct and exactly one number is missing.

## Quick Revision
```python
ans = 0

for i in range(len(nums) + 1):
    ans ^= i

for num in nums:
    ans ^= num

return ans
```

`ans ^= value` is shorthand for `ans = ans ^ value`.
