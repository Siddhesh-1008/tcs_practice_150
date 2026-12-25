# LeetCode 2149 — Rearrange Array Elements by Sign

## Problem
Given an even-length array `nums` with equal numbers of positive and negative integers, rearrange it so that:
1. Every consecutive pair has opposite signs.
2. Positive numbers keep their original relative order.
3. Negative numbers keep their original relative order.
4. The result starts with a positive number.

A new array is allowed.

## Example
Input:
```python
nums = [3, 1, -2, -5, 2, -4]
```
Output:
```python
[3, -2, 1, -5, 2, -4]
```
Positive numbers in original order: `[3, 1, 2]`  
Negative numbers in original order: `[-2, -5, -4]`

## Approach: Two Index Pointers + New Array
- `pos_index = 0` points to the next even index for a positive number.
- `neg_index = 1` points to the next odd index for a negative number.
- Create `ans` with the same length as `nums`.
- Traverse the original array. Put each positive number at `ans[pos_index]` and each negative number at `ans[neg_index]`.
- Increase the corresponding index by 2 after each placement.

Processing the original array from left to right preserves the relative order of numbers with the same sign.

## Python Code with Line-by-Line Comments
```python
class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:

        # Initialize index 0 for positive numbers
        pos_index = 0

        # Initialize index 1 for negative numbers
        neg_index = 1

        # Create a new array of the same length
        # Initially, all positions contain 0
        ans = [0] * len(nums)

        # Traverse every element of the original array
        for num in nums:

            # Check whether the current number is positive
            if num > 0:

                # Place the positive number at the next even index
                ans[pos_index] = num

                # Move to the next even index: 0, 2, 4, 6...
                pos_index = pos_index + 2

            # If the number is negative
            else:

                # Place the negative number at the next odd index
                ans[neg_index] = num

                # Move to the next odd index: 1, 3, 5, 7...
                neg_index = neg_index + 2

        # Return the rearranged array
        return ans
```

## Dry Run

Input:
```python
nums = [3, 1, -2, -5, 2, -4]
```

Initially:
```python
pos_index = 0
neg_index = 1
ans = [0, 0, 0, 0, 0, 0]
```

| Step | `num` | Condition | Index used | `ans` after placement |
|---:|---:|---|---:|---|
| 1 | 3 | Positive | 0 | `[3, 0, 0, 0, 0, 0]` |
| 2 | 1 | Positive | 2 | `[3, 0, 1, 0, 0, 0]` |
| 3 | -2 | Negative | 1 | `[3, -2, 1, 0, 0, 0]` |
| 4 | -5 | Negative | 3 | `[3, -2, 1, -5, 0, 0]` |
| 5 | 2 | Positive | 4 | `[3, -2, 1, -5, 2, 0]` |
| 6 | -4 | Negative | 5 | `[3, -2, 1, -5, 2, -4]` |

Final output:
```python
[3, -2, 1, -5, 2, -4]
```

## Index Pattern

| Sign | Index positions | Pointer update |
|---|---|---|
| Positive | `0, 2, 4, 6, ...` | `pos_index += 2` |
| Negative | `1, 3, 5, 7, ...` | `neg_index += 2` |

For the example:
```text
Index:  0   1   2   3   4   5
Sign:   +   -   +   -   +   -
Value:  3  -2   1  -5   2  -4
```

## Why Use a New Array?
Overwriting `nums` while iterating over it may change elements that have not yet been visited. A separate array `ans` avoids this problem.

## Important Points
- Positive numbers go to even indices.
- Negative numbers go to odd indices.
- Both pointers increase by 2 after placing a number.
- Traversing the input from left to right preserves the relative order of each sign.
- The problem guarantees equal counts of positive and negative numbers, so every destination index is valid.
- Return `ans`, not the original `nums`.

## Complexity Analysis

Let `n` be the length of the input array.

| Complexity | Value | Explanation |
|---|---|---|
| Time | `O(n)` | One traversal; each element is placed once. |
| Auxiliary Space | `O(n)` | The output array `ans` stores all `n` elements. |

## Quick Revision
```text
1. Set pos_index = 0.
2. Set neg_index = 1.
3. Create ans = [0] * len(nums).
4. Traverse nums from left to right.
5. If num > 0, place it at ans[pos_index], then add 2 to pos_index.
6. Otherwise, place it at ans[neg_index], then add 2 to neg_index.
7. Return ans.
```

**Pattern:** Two independent index pointers  
**Technique:** Sign-based placement using a new array  
**Problem:** LeetCode 2149 — Rearrange Array Elements by Sign
