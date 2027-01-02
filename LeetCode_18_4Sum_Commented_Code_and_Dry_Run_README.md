# LeetCode 18 – 4Sum
## Sorting + Two Pointers (Modified 3Sum Approach)

## Problem
Given an integer array `nums` and an integer `target`, return all unique quadruplets `[a, b, c, d]` such that `a + b + c + d == target`. Each quadruplet must use four different indices.

## Examples

| Input | Target | Output |
|---|---:|---|
| `[1, 0, -1, 0, -2, 2]` | `0` | `[[-2,-1,1,2], [-2,0,0,2], [-1,0,0,1]]` |
| `[2, 2, 2, 2, 2]` | `8` | `[[2,2,2,2]]` |
| `[1, 2, 3, 4]` | `10` | `[[1,2,3,4]]` |

## Approach: Sorting + Two Pointers

This extends the 3Sum technique:
1. Sort the array.
2. Use `i` to fix the first number.
3. Use `j` to fix the second number.
4. Use `k` and `l` to find the remaining two numbers.
5. If the sum is too small, move `k` right. If too large, move `l` left.
6. If the sum equals the target, save the quadruplet and move both pointers.
7. Skip duplicates to avoid repeated quadruplets.

## Python code with detailed comments and examples

```python
class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:

        # Example:
        # nums = [1, 0, -1, 0, -2, 2]
        # target = 0

        # Sort the array to enable two-pointer movement
        # and make duplicate values easy to skip.
        nums.sort()

        # Store all unique quadruplets.
        ans = []

        # Length of the array.
        n = len(nums)

        # First loop fixes the first number.
        for i in range(n):

            # Skip duplicate first numbers.
            # i > 0 ensures nums[i - 1] is a valid previous element.
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            # Second loop fixes the second number.
            for j in range(i + 1, n):

                # Skip duplicate second numbers for this i.
                # j > i + 1 ensures we do not skip the first j position.
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue

                # k starts immediately after j.
                k = j + 1

                # l starts at the last index.
                l = n - 1

                # Search for the remaining two numbers.
                while k < l:

                    # Calculate the sum of the four selected numbers.
                    total = nums[i] + nums[j] + nums[k] + nums[l]

                    # Sum is too small: move k right to increase it.
                    if total < target:
                        k += 1

                    # Sum is too large: move l left to decrease it.
                    elif total > target:
                        l -= 1

                    # Sum matches target: we found a quadruplet.
                    else:
                        ans.append([nums[i], nums[j], nums[k], nums[l]])

                        # Move both pointers to look for another pair.
                        k += 1
                        l -= 1

                        # Skip duplicate values at k.
                        while k < l and nums[k] == nums[k - 1]:
                            k += 1

                        # Skip duplicate values at l.
                        while k < l and nums[l] == nums[l + 1]:
                            l -= 1

        # Return all unique quadruplets.
        return ans


# Example 1
obj = Solution()
nums = [1, 0, -1, 0, -2, 2]
target = 0
print(obj.fourSum(nums, target))
# Output:
# [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]


# Example 2
nums = [2, 2, 2, 2, 2]
target = 8
print(obj.fourSum(nums, target))
# Output: [[2, 2, 2, 2]]


# Example 3
nums = [1, 2, 3, 4]
target = 10
print(obj.fourSum(nums, target))
# Output: [[1, 2, 3, 4]]
```

> On a coding platform, submit only the `Solution` class if the platform provides its own test harness. The example calls are for local testing.

## Dry run – Example 1

Input:
```python
nums = [1, 0, -1, 0, -2, 2]
target = 0
```

After sorting:
```python
nums = [-2, -1, 0, 0, 1, 2]
```

| i | j | k | l | Selected values | Sum | Action |
|---:|---:|---:|---:|---|---:|---|
| 0 | 1 | 2 | 5 | -2,-1,0,2 | -1 | Move k right |
| 0 | 1 | 3 | 5 | -2,-1,0,2 | -1 | Move k right |
| 0 | 1 | 4 | 5 | -2,-1,1,2 | 0 | Store quadruplet |
| 0 | 2 | 3 | 5 | -2,0,0,2 | 0 | Store quadruplet |
| 1 | 2 | 3 | 5 | -1,0,0,2 | 1 | Move l left |
| 1 | 2 | 3 | 4 | -1,0,0,1 | 0 | Store quadruplet |

Output:
```python
[
    [-2, -1, 1, 2],
    [-2, 0, 0, 2],
    [-1, 0, 0, 1]
]
```

## Understanding the four indices

| Variable | Role |
|---|---|
| `i` | Fixes the first number |
| `j` | Fixes the second number |
| `k` | Left pointer for the remaining pair |
| `l` | Right pointer for the remaining pair |

### Pointer movement

| Condition | Action | Reason |
|---|---|---|
| `total < target` | `k += 1` | Need a larger sum |
| `total > target` | `l -= 1` | Need a smaller sum |
| `total == target` | Save answer, move both | Found a valid quadruplet |

## Why skip duplicates?

The problem asks for unique quadruplets:
- `i > 0 and nums[i] == nums[i - 1]` skips a repeated first value.
- `j > i + 1 and nums[j] == nums[j - 1]` skips a repeated second value for the current `i`.
- After finding a quadruplet, the `while` loops skip repeated `k` and `l` values.

Use `k < l` to ensure the two pointers have not crossed.

## 3Sum vs 4Sum

| Feature | 3Sum | 4Sum |
|---|---|---|
| Fixed numbers | 1 | 2 |
| Two pointers | 2 | 2 |
| Time complexity | `O(n²)` | `O(n³)` |

## Common mistakes

1. Using `i < n` for duplicate checking. Use `i > 0`.
2. Starting `k` at `i + 1`. It must start at `j + 1`.
3. Using `while k > l`. The correct condition is `while k < l`.
4. Writing `num[k]` or `num[l]` instead of `nums[k]` and `nums[l]`.
5. Forgetting duplicate checks, which can produce repeated quadruplets.
6. Forgetting to move both pointers after finding a valid quadruplet.

## Complexity analysis

Let `n` be the number of elements.
- **Time:** `O(n³)` – sorting is `O(n log n)`; the two fixed-index loops and two-pointer scan take `O(n³)`.
- **Auxiliary space:** `O(1)` excluding sorting implementation details and output.
- **Output space:** Depends on the number of unique quadruplets.

## Quick revision

- Sort the array.
- `i` fixes the first number.
- `j` fixes the second number.
- `k` and `l` find the remaining pair.
- Smaller sum → `k += 1`.
- Larger sum → `l -= 1`.
- Equal sum → append, move both pointers, skip duplicates.
- Time: `O(n³)`.
- Auxiliary space: `O(1)` excluding sorting and output.

**LeetCode:** 18 – 4Sum.
