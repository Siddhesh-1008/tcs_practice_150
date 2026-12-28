# LeetCode 1838 — Frequency of the Most Frequent Element

## 1. Problem in simple words

You are given an array `nums` and an integer `k`.

You may **increase** any element by `1` in one operation. You can perform at most `k` operations in total.

Your task is to return the **largest number of elements that can be made equal**.

Important:
- You can only increase values, not decrease them.
- You can distribute the `k` operations across different elements.
- You do not need to use all `k` operations.
- The answer is the maximum frequency you can achieve, not the value of the element.

## 2. Example

```python
nums = [1, 4, 8, 13]
k = 5
```

We can make `1` equal to `4`:
- `1 → 4` takes 3 operations; `4` takes 0.
- Total = 3, so `[4, 4]` is possible.

We can also make `8` equal to `13`:
- `8 → 13` takes 5 operations; `13` takes 0.
- Total = 5, so `[13, 13]` is possible.

Can we make 3 elements equal? The cheapest group of 3 is `[1, 4, 8]`, making all of them 8:
- `1 → 8` takes 7 operations.
- `4 → 8` takes 4 operations.
- `8 → 8` takes 0 operations.
- Total = 11, but only 5 are available.

Therefore, the answer is `2`.

## 3. Key idea: Sorting + Sliding Window

First sort the array.

Why sort?
- The rightmost element of a window is its largest element.
- We can increase the smaller elements until they equal that rightmost element.
- We never need to decrease a number.

A **window** is a continuous part of the sorted array, from index `left` to index `right`.

- `right` expands the window by adding a new element.
- If the window needs more than `k` operations, move `left` forward to shrink it.
- Keep the largest valid window size.

## 4. Important formula

For a window from `left` to `right`:

```text
window_size = right - left + 1
target = nums[right]
actual_sum = sum of all values in the window

required_operations = target * window_size - actual_sum
```

Why?
The sum after making every element equal to `target` would be `target * window_size`.
The current sum is `actual_sum`.
Their difference is the number of increments needed.

- If `required_operations <= k`, the window is valid.
- If `required_operations > k`, shrink the window from the left.

## 5. Fully commented Python solution

```python
class Solution:
    def maxFrequency(self, nums: list[int], k: int) -> int:

        # Sort numbers so the largest number in the current
        # window is always at index 'right'.
        nums.sort()

        # Starting index of the current window.
        left = 0

        # Sum of all numbers currently inside the window.
        actual_sum = 0

        # Largest valid window size found so far.
        max_freq = 0

        # Move the right pointer through the array.
        for right in range(len(nums)):

            # Add the newly included number to the window sum.
            actual_sum += nums[right]

            # Calculate increments needed to make every number
            # in this window equal to nums[right] (the target).
            #
            # Required operations =
            # target * window size - current window sum
            #
            # If this is greater than k, the window is invalid.
            while nums[right] * (right - left + 1) - actual_sum > k:

                # Remove the leftmost number from the window sum.
                actual_sum -= nums[left]

                # Shrink the window from the left.
                left += 1

            # The window is now valid.
            # Its size is how many elements can be made equal.
            max_freq = max(max_freq, right - left + 1)

        # Return the largest valid window size.
        return max_freq
```

## 6. Dry run — `nums = [1, 4, 8, 13]`, `k = 5`

The array is already sorted.

| right | Window checked | Target | Actual sum | Operations needed | Result |
|---:|---|---:|---:|---:|---|
| 0 | `[1]` | 1 | 1 | 1×1−1 = 0 | Valid; max = 1 |
| 1 | `[1, 4]` | 4 | 5 | 4×2−5 = 3 | Valid; max = 2 |
| 2 | `[1, 4, 8]` | 8 | 13 | 8×3−13 = 11 | Invalid; remove 1 |
| 2 | `[4, 8]` | 8 | 12 | 8×2−12 = 4 | Valid; max = 2 |
| 3 | `[4, 8, 13]` | 13 | 25 | 13×3−25 = 14 | Invalid; remove 4 |
| 3 | `[8, 13]` | 13 | 21 | 13×2−21 = 5 | Valid; max = 2 |

Final answer: `2`.

The `while` loop may remove more than one element if needed. It keeps shrinking until the window becomes valid.

## 7. Another example — `nums = [1, 2, 4]`, `k = 5`

To make all three numbers equal to 4:
- `1 → 4` takes 3 increments.
- `2 → 4` takes 2 increments.
- `4 → 4` takes 0 increments.

Total = `3 + 2 + 0 = 5`.

We can make `[4, 4, 4]`, so the answer is `3`.

## 8. What each variable means

| Variable | Meaning |
|---|---|
| `nums` | Input array; sorted first |
| `k` | Maximum number of increments allowed |
| `left` | Starting index of the current window |
| `right` | Ending index of the current window |
| `actual_sum` | Sum of values inside the current window |
| `nums[right]` | Target value for the current window |
| `max_freq` | Largest valid window size found so far |

## 9. Why `while`, not `if`?

A window may still be invalid after removing just one element.
Keep removing from the left **until** the required operations are at most `k`.

```python
while required_operations > k:
    actual_sum -= nums[left]
    left += 1
```

## 10. Common mistakes

1. Forgetting to sort the array.
2. Using `nums[right]` as the answer — it is the target value, not the frequency.
3. Forgetting `+1` in window size: `right - left + 1`.
4. Using `if` instead of `while`.
5. Forgetting to subtract the removed value from `actual_sum`.
6. Thinking `k` is the target value — `k` is the total number of increments available.

## 11. Complexity

- Sorting: `O(n log n)`
- Sliding window: `O(n)` — each pointer moves forward at most `n` times.
- Overall time: `O(n log n)`
- Auxiliary space: `O(1)` for the sliding-window logic, excluding sorting implementation details.

## 12. Quick revision

1. Sort the array.
2. Expand the window using `right`.
3. Add `nums[right]` to `actual_sum`.
4. Treat `nums[right]` as the target.
5. Calculate `target * window_size - actual_sum`.
6. If operations exceed `k`, shrink from the left using `while`.
7. Update `max_freq` with the valid window size.
8. Return `max_freq`.

**One-line memory trick:** Sort → Expand → Calculate cost → Shrink if needed → Update maximum frequency.
