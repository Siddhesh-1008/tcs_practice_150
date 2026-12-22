# Second Largest Element in an Array

## Problem
Given an integer array `nums`, return the **second-largest distinct element**. If no second-largest distinct value exists, return `-1`.

Duplicates do not count as a separate second-largest value.

Examples:
- `[8, 8, 7, 6, 5]` → `7`
- `[10, 10, 10]` → `-1`
- `[7, 7, 2, 2, 10, 10, 10]` → `7`

## Approach: One Traversal

Maintain two variables:
- `largest`: largest value found so far.
- `second`: second-largest distinct value found so far.

For each number:
1. If it is greater than `largest`, move the old `largest` into `second`, then update `largest`.
2. Otherwise, if it is greater than `second` and not equal to `largest`, update `second`.
3. If `second` was never updated, return `-1`.

## Python code with detailed comments

```python
class Solution:
    def secondLargestElement(self, nums):

        # Initially, no largest or second-largest value is found.
        # Negative infinity is smaller than every valid integer.
        largest = float('-inf')
        second = float('-inf')

        # Visit every number in the array one by one.
        for num in nums:

            # Case 1: Current number is bigger than the largest so far.
            if num > largest:

                # The old largest becomes the second largest.
                second = largest

                # The current number becomes the new largest.
                largest = num

            # Case 2: Current number is not the largest.
            # It must be greater than second and different from largest.
            elif num > second and num != largest:

                # Update the second-largest distinct value.
                second = num

        # If second was never updated, there is no second distinct value.
        if second == float('-inf'):
            return -1

        # Return the second-largest distinct value.
        return second
```

## Understand the important `elif` condition

```python
elif num > second and num != largest:
    second = num
```

Both conditions must be true.

### 1. `num > second`

The current number must be greater than the second-largest value found so far.

Example:

```text
second = 7
num = 9

9 > 7  -> True
```

So 9 can become the new second-largest candidate.

### 2. `num != largest`

The current number must not equal the largest value. This prevents a duplicate of the largest number from being counted as second largest.

Example:

```text
largest = 8
second = 7
num = 8

8 != 8 -> False
```

So the duplicate 8 is ignored.

### Both conditions together

| `num` | `largest` | `second` | `num > second` | `num != largest` | Update? |
|---:|---:|---:|---|---|---|
| 8 | 8 | -∞ | True | False | No |
| 7 | 8 | -∞ | True | True | Yes, second = 7 |
| 6 | 8 | 7 | False | True | No |
| 5 | 8 | 7 | False | True | No |

## Complete dry run

Input:

```python
nums = [8, 8, 7, 6, 5]
```

Initially:

```text
largest = -infinity
second  = -infinity
```

| Step | `num` | `largest` before | `second` before | What happens? | `largest` after | `second` after |
|---:|---:|---:|---:|---|---:|---:|
| 1 | 8 | -∞ | -∞ | New largest | 8 | -∞ |
| 2 | 8 | 8 | -∞ | Duplicate largest; ignore | 8 | -∞ |
| 3 | 7 | 8 | -∞ | Valid second largest | 8 | 7 |
| 4 | 6 | 8 | 7 | Smaller than second; ignore | 8 | 7 |
| 5 | 5 | 8 | 7 | Smaller than second; ignore | 8 | 7 |

Final values:

```text
largest = 8
second  = 7
```

**Output: `7`**

## Another example: A new largest appears

Input:

```python
nums = [10, 5, 20]
```

| `num` | What happens? | `largest` | `second` |
|---:|---|---:|---:|
| 10 | First largest found | 10 | -∞ |
| 5 | Becomes second largest | 10 | 5 |
| 20 | Old largest (10) moves to second | 20 | 10 |

Output: `10`.

This is why `second = largest` must happen before `largest = num`.

## Edge cases

| Input | Output | Explanation |
|---|---:|---|
| `[10, 10, 10]` | -1 | Only one distinct value |
| `[5]` | -1 | Only one element |
| `[5, 4, 3]` | 4 | Second-largest is 4 |
| `[-1, -2, -3]` | -2 | Works with negative values |
| `[7, 7, 2, 2, 10, 10, 10]` | 7 | Second-largest distinct value |

## Complexity
- **Time:** `O(n)` — each element is visited exactly once.
- **Extra space:** `O(1)` — only two variables are used.

## Quick revision

```python
if num > largest:
    second = largest
    largest = num

elif num > second and num != largest:
    second = num
```

Remember:
- `largest` stores the biggest value found so far.
- `second` stores the second-biggest **distinct** value found so far.
- `num != largest` prevents duplicate largest values from being counted twice.
- `num > second` makes sure we update `second` only with a bigger candidate.
