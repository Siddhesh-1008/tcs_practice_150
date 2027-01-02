# LeetCode 31 – Next Permutation

## Problem
Rearrange `nums` into the next lexicographically greater permutation. If no greater permutation exists, rearrange it into ascending order. Modify the original list in-place; do not return a new list.

## Examples

| Input | Output |
|---|---|
| `[1, 3, 2]` | `[2, 1, 3]` |
| `[1, 2, 3]` | `[1, 3, 2]` |
| `[3, 2, 1]` | `[1, 2, 3]` |
| `[1, 1, 5]` | `[1, 5, 1]` |

## Approach: Four steps

1. Find the breakpoint from right to left: the first index `i` where `nums[i] < nums[i + 1]`.
2. If no breakpoint exists, reverse the entire array.
3. Find the rightmost element greater than `nums[index]` and swap them.
4. Reverse the suffix after the breakpoint.

## Python code with detailed comments and examples

```python
class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        # Number of elements in the array.
        n = len(nums)

        # Initially assume that no breakpoint exists.
        index = -1

        # STEP 1: FIND THE BREAKPOINT
        # Scan from right to left and find the first position
        # where the current number is smaller than the next number.
        #
        # Example: [1, 3, 2]
        # Check 3 < 2 -> False
        # Check 1 < 3 -> True
        # So index = 0 and nums[index] = 1.
        for i in range(n - 2, -1, -1):
            if nums[i] < nums[i + 1]:
                index = i
                break

        # STEP 2: HANDLE THE CASE WITH NO BREAKPOINT
        # If index is still -1, the array is in descending order.
        # Example: [3, 2, 1] is the largest permutation.
        # Reverse it to get the smallest permutation: [1, 2, 3].
        if index == -1:
            nums.reverse()
            return

        # STEP 3: FIND THE NEXT GREATER ELEMENT AND SWAP
        # Search from the right for the first number greater
        # than nums[index].
        #
        # Example: [1, 3, 2], index = 0, breakpoint value = 1.
        # From the right, 2 > 1, so swap 1 and 2.
        # [1, 3, 2] becomes [2, 3, 1].
        for i in range(n - 1, index, -1):
            if nums[i] > nums[index]:
                nums[index], nums[i] = nums[i], nums[index]
                break

        # STEP 4: REVERSE THE SUFFIX
        # Reverse all elements after the breakpoint.
        #
        # Before: [2, 3, 1]
        # Suffix:      [3, 1]
        # After:  [2, 1, 3]
        #
        # This makes the suffix as small as possible,
        # giving us the immediate next permutation.
        nums[index + 1:] = reversed(nums[index + 1:])

        # No return is needed: nums has been modified in-place.


# Example 1
obj = Solution()
nums = [1, 3, 2]
obj.nextPermutation(nums)
print(nums)
# Output: [2, 1, 3]

# Example 2
nums = [1, 2, 3]
obj.nextPermutation(nums)
print(nums)
# Output: [1, 3, 2]

# Example 3
nums = [3, 2, 1]
obj.nextPermutation(nums)
print(nums)
# Output: [1, 2, 3]

# Example 4
nums = [1, 1, 5]
obj.nextPermutation(nums)
print(nums)
# Output: [1, 5, 1]
```

> **LeetCode submission:** Submit the `Solution` class only. The example calls are for local testing. LeetCode expects in-place modification and no returned array.

## Detailed dry run – `[1, 3, 2]`

### Step 1: Find breakpoint

| Check | Result |
|---|---|
| `nums[1] < nums[2]` → `3 < 2` | False |
| `nums[0] < nums[1]` → `1 < 3` | True |

Therefore, `index = 0` and breakpoint value is `1`.

### Step 2: Find the next greater element

Start from the right:
- `nums[2] = 2`
- `2 > 1` is True.

### Step 3: Swap

`[1, 3, 2]` → `[2, 3, 1]`

### Step 4: Reverse suffix

Suffix after index `0` is `[3, 1]`.

`[2, 3, 1]` → `[2, 1, 3]`

Final output: `[2, 1, 3]`

## Why scan from right to left?

The suffix to the right of the breakpoint is in descending order. It is already the largest possible arrangement for those elements. To get the immediate next permutation, increase the breakpoint by the smallest possible amount, then arrange the suffix in ascending order.

## Common mistakes

1. Checking `index == -1` inside the breakpoint loop. Check it after the loop.
2. Putting the swap and suffix reversal inside the breakpoint loop. They must happen after the breakpoint is found.
3. Incorrect swap: `nums[index], nums[i] = nums[i], nums[i]`. Correct: `nums[index], nums[i] = nums[i], nums[index]`.
4. Forgetting to reverse the suffix after swapping.
5. Returning `nums` on LeetCode. The method should modify the list in-place and return nothing.
6. Forgetting the no-breakpoint case.

## Complexity

- **Time:** `O(n)` – breakpoint search, next-greater search, and suffix reversal are linear.
- **Auxiliary space:** The algorithm is in-place, but Python's `nums[index + 1:]` creates a temporary slice, so this exact suffix-reversal statement can use `O(n)` temporary memory in the worst case. An explicit two-pointer reversal avoids that allocation.

## Quick revision

- Find rightmost `i` where `nums[i] < nums[i + 1]`.
- If none exists, reverse the whole array.
- Find rightmost value greater than `nums[index]`.
- Swap.
- Reverse suffix after `index`.
- Modify `nums` in-place; return nothing.

**Platform:** LeetCode 31 – Next Permutation  
**Difficulty:** Medium  
**Pattern:** Array / Two Pointers
