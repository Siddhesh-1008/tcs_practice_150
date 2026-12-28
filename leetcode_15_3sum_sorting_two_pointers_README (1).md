# LeetCode 15 — 3Sum

## Problem
Given an integer array `nums`, return all unique triplets whose three values sum to zero. The three values must come from different indices, and duplicate triplets are not allowed.

## Example
**Input**
```python
nums = [2, -2, 0, 3, -3, 5]
```
**Output**
```python
[[-3, -2, 5], [-3, 0, 3], [-2, 0, 2]]
```

## Approach: Sorting + Two Pointers
1. Sort the array.
2. Fix the first number with pointer `i`.
3. Set `j = i + 1` and `k = n - 1`.
4. Calculate `nums[i] + nums[j] + nums[k]`.
   - If the sum is negative, increment `j`.
   - If the sum is positive, decrement `k`.
   - If the sum is zero, store the triplet and move both pointers.
5. Skip duplicates to avoid repeated triplets.

## Python Code with Detailed Comments

```python
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:

        # Example:
        # nums = [2, -2, 0, 3, -3, 5]

        # Store all unique triplets here
        ans = []

        # STEP 1: Sort the array
        # Before: [2, -2, 0, 3, -3, 5]
        # After:  [-3, -2, 0, 2, 3, 5]
        nums.sort()

        n = len(nums)

        # STEP 2: Fix the first number using i
        # Example: i = 0 means nums[i] = -3.
        # We now need two numbers whose sum is +3.
        for i in range(n):

            # Skip a repeated first number.
            # Example: if nums[i] == nums[i-1], this first
            # value was already checked, so skip it.
            if i > 0 and nums[i] == nums[i-1]:
                continue

            # STEP 3: Set two pointers
            # j starts just after i; k starts at the last index.
            # For i = 0: j = 1 (value -2), k = 5 (value 5).
            j = i + 1
            k = n - 1

            # STEP 4: Search while the pointers have not crossed
            while j < k:

                # Add the three selected values.
                # Example: -3 + (-2) + 5 = 0.
                total = nums[i] + nums[j] + nums[k]

                # CASE 1: Sum is negative.
                # We need a larger sum, so move j right.
                if total < 0:
                    j += 1

                # CASE 2: Sum is positive.
                # We need a smaller sum, so move k left.
                elif total > 0:
                    k -= 1

                # CASE 3: Sum is zero: valid triplet found.
                else:
                    # Example: store [-3, -2, 5].
                    ans.append([nums[i], nums[j], nums[k]])

                    # Move both pointers to search for another triplet.
                    j += 1
                    k -= 1

                    # Skip duplicate values at j.
                    # If nums[j] equals the previous value,
                    # it could create the same triplet again.
                    while j < k and nums[j] == nums[j-1]:
                        j += 1

                    # Skip duplicate values at k.
                    # If nums[k] equals the next value,
                    # it could create the same triplet again.
                    while j < k and nums[k] == nums[k+1]:
                        k -= 1

        # Return all unique triplets whose sum is zero.
        return ans
```

## Dry Run

Input:
```python
nums = [2, -2, 0, 3, -3, 5]
```

After sorting:
```text
[-3, -2, 0, 2, 3, 5]
```

### First, fix i at -3

| i value | j value | k value | Sum | Action |
|---:|---:|---:|---:|---|
| -3 | -2 | 5 | 0 | Store `[-3, -2, 5]` |
| -3 | 0 | 3 | 0 | Store `[-3, 0, 3]` |

### Next, fix i at -2

| i value | j value | k value | Sum | Action |
|---:|---:|---:|---:|---|
| -2 | 0 | 2 | 0 | Store `[-2, 0, 2]` |

Final output:
```python
[[-3, -2, 5], [-3, 0, 3], [-2, 0, 2]]
```

## Pointer Logic

| Condition | Action | Reason |
|---|---|---|
| `total < 0` | `j += 1` | Move to a larger value to increase the sum |
| `total > 0` | `k -= 1` | Move to a smaller value to decrease the sum |
| `total == 0` | Save triplet, move both | A valid triplet is found |

## Why Skip Duplicates?
- `if i > 0 and nums[i] == nums[i-1]`: skips a repeated first value.
- `while j < k and nums[j] == nums[j-1]`: skips repeated left-pointer values after saving a triplet.
- `while j < k and nums[k] == nums[k+1]`: skips repeated right-pointer values after saving a triplet.

Repeated values are allowed within a triplet if they come from different indices. For example, `[-1, -1, 2]` is valid.

## Complexity Analysis

| Part | Complexity |
|---|---|
| Sorting | `O(n log n)` |
| Outer loop + two-pointer scans | `O(n²)` |
| Overall time | `O(n²)` |
| Auxiliary space | `O(1)` excluding sorting and output |

## Quick Revision
1. Sort the array.
2. Fix the first number using `i`.
3. Set `j = i + 1`, `k = n - 1`.
4. Calculate the three-number sum.
5. Negative sum: increment `j`.
6. Positive sum: decrement `k`.
7. Zero sum: save the triplet and move both pointers.
8. Skip duplicates.
9. Return `ans`.

**Key idea:** Sorting + Two Pointers reduces the straightforward three-loop `O(n³)` search to `O(n²)`.
