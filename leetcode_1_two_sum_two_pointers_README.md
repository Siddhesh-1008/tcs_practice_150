# LeetCode 1 — Two Sum (Two Pointer Approach)

## Problem
Given `nums` and `target`, return the original indices of two different elements whose sum equals `target`. The answer can be in any order.

## Key idea
Two Pointers works on a sorted array. Since LeetCode asks for original indices, first store each number with its original index as `(number, index)`, then sort those tuples.

Example:
```python
nums = [2, 7, 11, 15]
arr = [(2, 0), (7, 1), (11, 2), (15, 3)]
```

## Python solution with comments

```python
class Solution:
    def twoSum(self, nums, target):

        # Create a list to store each number with its original index.
        arr = []

        # Visit every element in the original array.
        for i in range(len(nums)):

            # Store (number, original index) together.
            # Example: (2, 0) means number 2 was originally at index 0.
            arr.append((nums[i], i))

        # Sort by number. The original index stays attached to its number.
        arr.sort()

        # Start one pointer at the smallest number.
        left = 0

        # Start the other pointer at the largest number.
        right = len(arr) - 1

        # Continue while the pointers refer to two different elements.
        while left < right:

            # [0] gets the number from each tuple.
            total = arr[left][0] + arr[right][0]

            # Sum is too small: move left to a bigger number.
            if total < target:
                left = left + 1

            # Sum is too large: move right to a smaller number.
            elif total > target:
                right = right - 1

            # Sum equals target: return the original indices.
            else:
                # [1] gets the original index from each tuple.
                return [arr[left][1], arr[right][1]]

        # Fallback if no pair is found.
        return [-1, -1]
```

## Dry run — Example 1

Input:
```python
nums = [2, 7, 11, 15]
target = 9
```

After storing and sorting:
```python
arr = [(2, 0), (7, 1), (11, 2), (15, 3)]
left = 0
right = 3
```

| Iteration | Left tuple | Right tuple | Sum | Action |
|---:|---|---|---:|---|
| 1 | `(2, 0)` | `(15, 3)` | 17 | Too large, decrement `right` |
| 2 | `(2, 0)` | `(11, 2)` | 13 | Too large, decrement `right` |
| 3 | `(2, 0)` | `(7, 1)` | 9 | Found |

Return:
```python
[arr[0][1], arr[1][1]]
# [0, 1]
```

## Dry run — Example 2

Input:
```python
nums = [3, 2, 4]
target = 6
```

After storing:
```python
arr = [(3, 0), (2, 1), (4, 2)]
```

After sorting:
```python
arr = [(2, 1), (3, 0), (4, 2)]
```

| Iteration | Left tuple | Right tuple | Sum | Action |
|---:|---|---|---:|---|
| 1 | `(2, 1)` | `(4, 2)` | 6 | Found |

Return original indices:
```python
[1, 2]
```

## Tuple indexing

For:
```python
arr = [(2, 1), (3, 0), (4, 2)]
```

| Expression | Meaning | Value |
|---|---|---:|
| `arr[0]` | First tuple | `(2, 1)` |
| `arr[0][0]` | Number in first tuple | `2` |
| `arr[0][1]` | Original index | `1` |
| `arr[2][0]` | Number in last tuple | `4` |
| `arr[2][1]` | Original index | `2` |

Remember: `[0]` means number; `[1]` means original index.

## Why move the pointers?

Because the list is sorted:
- If `total < target`, increment `left` to get a bigger number.
- If `total > target`, decrement `right` to get a smaller number.
- If `total == target`, return the original indices.

## Complexity

Let `n` be the length of `nums`.

| Operation | Time |
|---|---:|
| Build `arr` | O(n) |
| Sort `arr` | O(n log n) |
| Two pointer scan | O(n) |
| **Total time** | **O(n log n)** |
| **Extra space** | **O(n)** |

## Common mistakes

1. After sorting `arr`, use `arr[right][0]`, not `nums[right]`.
2. Return `arr[left][1]` and `arr[right][1]` because these are the original indices.
3. Do not sort `nums` directly unless you have preserved its original indices.
4. Use `left < right` so the same element is never used twice.

## Hash Map vs Two Pointers

| Approach | Time | Extra space |
|---|---:|---:|
| Hash Map | O(n) average | O(n) |
| Two Pointers with sorting | O(n log n) | O(n) |

For standard LeetCode Two Sum, Hash Map is faster on average. Two Pointers is useful when the input is already sorted or when original indices are preserved while sorting.

## Quick revision

1. Store `(number, original_index)` in a new list.
2. Sort the list.
3. Initialize `left = 0`, `right = len(arr) - 1`.
4. Calculate the sum using `arr[left][0] + arr[right][0]`.
5. If the sum is small, increment `left`.
6. If the sum is large, decrement `right`.
7. If the sum matches, return `[arr[left][1], arr[right][1]]`.

**Pattern:** Sort while preserving original indices → Two Pointers → Return original indices.
