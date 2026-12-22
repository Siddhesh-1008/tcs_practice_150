# Find the Largest Element in an Array

## Problem
Given an array of integers, find and return its largest element.

Example: `arr = [10, 5, 25, 8, 15]` → output: `25`.

## Approach
1. Assume the first element is the largest.
2. Check the remaining elements one by one.
3. If the current element is greater, update `largest`.
4. Return `largest` after checking the array.

## Python code with detailed comments

```python
class Solution:
    def largestElement(self, arr):

        # Assume the first element is the largest.
        # Example: arr[0] = 10, so largest = 10.
        largest = arr[0]

        # Start from index 1 because index 0 is already considered.
        # For this example, i will be 1, 2, 3, 4.
        for i in range(1, len(arr)):

            # Check whether the current element is greater
            # than the largest element found so far.
            if arr[i] > largest:

                # If it is greater, update largest.
                largest = arr[i]

        # After checking all elements, return the largest value.
        return largest
```

## Detailed dry run

Input:

```python
arr = [10, 5, 25, 8, 15]
```

Initially, `largest = arr[0] = 10`.

| Step | Index `i` | `arr[i]` | `largest` before | Condition `arr[i] > largest` | `largest` after |
|---:|---:|---:|---:|---|---:|
| Initial | 0 | 10 | — | First element | 10 |
| 1 | 1 | 5 | 10 | False | 10 |
| 2 | 2 | 25 | 10 | True | 25 |
| 3 | 3 | 8 | 25 | False | 25 |
| 4 | 4 | 15 | 25 | False | 25 |

**Final output:** `25`

## Important lines explained

### `largest = arr[0]`
Start with the first array element as the current largest. This is safer than `largest = 0`, because the array may contain only negative numbers.

Example: `[-8, -3, -10, -5]` has largest value `-3`. Starting from 0 would give an incorrect answer.

### `range(1, len(arr))`
The first element is already stored in `largest`, so start checking from index 1.

### `if arr[i] > largest`
Check whether the current element is bigger than the largest value found so far.

### `largest = arr[i]`
Update the largest value only when a bigger element is found.

## Complexity
- **Time:** `O(n)` — each element is checked once.
- **Extra space:** `O(1)` — only one extra variable is used.

## Quick revision

```python
largest = arr[0]

for i in range(1, len(arr)):
    if arr[i] > largest:
        largest = arr[i]

return largest
```

**Remember:** Initialize with `arr[0]`, compare every remaining element, and update only when you find a bigger value.
