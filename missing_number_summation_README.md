# LeetCode 268 — Missing Number (Summation Approach)

## Problem
Given `n` distinct numbers in the range `[0, n]`, return the one missing number.

Example:
```python
nums = [3, 0, 1]
# Output: 2
```

## Approach
The expected sum of all numbers from `0` to `n` is:

`expected_sum = n * (n + 1) // 2`

Subtract the actual array sum from the expected sum:

`missing_number = expected_sum - actual_sum`

## Python Code with Comments
```python
class Solution:
    def missingNumber(self, nums: list[int]) -> int:

        # Find the number of elements in the array.
        # Example: [3, 0, 1] has 3 elements, so n = 3.
        # The complete range is therefore 0, 1, 2, 3.
        n = len(nums)

        # Calculate the expected sum of all numbers from 0 to n.
        # Formula: n * (n + 1) // 2
        expected_sum = n * (n + 1) // 2

        # Start the actual sum at 0.
        actual_sum = 0

        # Visit each number that is present in the array.
        for num in nums:
            # Add the current number to the running total.
            actual_sum += num

        # The difference is the number missing from the expected range.
        return expected_sum - actual_sum
```

## Dry Run
Input: `nums = [3, 0, 1]`

1. `n = len(nums) = 3`
2. Expected range: `[0, 1, 2, 3]`
3. Expected sum: `3 * (3 + 1) // 2 = 6`
4. Actual sum:

| Current `num` | `actual_sum` |
|---:|---:|
| 3 | 3 |
| 0 | 3 |
| 1 | 4 |

5. Missing number: `6 - 4 = 2`

**Output: `2`**

## Complexity
- **Time:** O(n) — one pass through the array; the formula takes O(1).
- **Auxiliary space:** O(1) — only a fixed number of variables.

## Quick Revision
```python
n = len(nums)
expected_sum = n * (n + 1) // 2
actual_sum = sum(nums)
return expected_sum - actual_sum
```

The main code uses a loop to calculate `actual_sum` so the addition process is visible. Python's `sum(nums)` is a shorter equivalent.
