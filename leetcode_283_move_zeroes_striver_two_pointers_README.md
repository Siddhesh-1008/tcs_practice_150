# LeetCode 283 — Move Zeroes (Striver's Two-Pointer / Swap Approach)

## Problem
Move all zeros in `nums` to the end while preserving the order of non-zero elements. Modify the original array in-place.

Example:
```python
nums = [0, 1, 0, 3, 12]
# Output: [1, 3, 12, 0, 0]
```

## Approach: Find First Zero, Then Swap

- `i` traverses the array to find non-zero elements.
- `j` stores the index of the first zero / next position where a non-zero element should go.

Steps:
1. Set `j = -1`.
2. Find the first zero. Store its index in `j` and stop the search.
3. If `j == -1`, there are no zeros, so return.
4. Start scanning from `j + 1`.
5. If `nums[i]` is non-zero, swap `nums[i]` and `nums[j]`.
6. Increase `j` after each swap.

## Python Code with Detailed Comments

```python
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:

        # Example:
        # nums = [0, 1, 0, 3, 12]

        # j initially -1 rakha hai.
        # Ye first zero ka index store karega.
        j = -1

        # Step 1: Find the first zero in the array.
        for i in range(len(nums)):

            # Check if current element is zero.
            if nums[i] == 0:

                # i = 0 par zero mila, so j = 0.
                j = i

                # First zero mil gaya, loop stop.
                break

        # Agar j = -1 hai, array mein zero nahi hai.
        # Example: [1, 2, 3, 4] — already correct.
        if j == -1:
            return

        # Step 2: First zero ke baad se array traverse karo.
        # j = 0, so loop i = 1 se start hoga.
        for i in range(j + 1, len(nums)):

            # Agar current element non-zero hai:
            if nums[i] != 0:

                # Non-zero element ko first available zero ke saath swap karo.
                # i = 1: [0, 1, 0, 3, 12] -> [1, 0, 0, 3, 12]
                # i = 3: [1, 0, 0, 3, 12] -> [1, 3, 0, 0, 12]
                # i = 4: [1, 3, 0, 0, 12] -> [1, 3, 12, 0, 0]
                nums[i], nums[j] = nums[j], nums[i]

                # Next zero position par move karo.
                j += 1
```

## Detailed Dry Run

Input:
```python
nums = [0, 1, 0, 3, 12]
```

### Step 1: Find the first zero

Initially `j = -1`.

| `i` | `nums[i]` | Action | `j` |
|---:|---:|---|---:|
| 0 | 0 | First zero found; stop loop | 0 |

The first zero is at index 0, so `j = 0`.

### Step 2: Traverse from `j + 1`

The second loop starts at index 1.

| `i` | `nums[i]` | Action | Array after action | `j` |
|---:|---:|---|---|---:|
| 1 | 1 | Swap indexes 1 and 0 | `[1, 0, 0, 3, 12]` | 1 |
| 2 | 0 | Skip; no swap | `[1, 0, 0, 3, 12]` | 1 |
| 3 | 3 | Swap indexes 3 and 1 | `[1, 3, 0, 0, 12]` | 2 |
| 4 | 12 | Swap indexes 4 and 2 | `[1, 3, 12, 0, 0]` | 3 |

Final output:
```python
[1, 3, 12, 0, 0]
```

## Understanding the Two Pointers

### `i` — Traversal pointer
- Checks elements after the first zero.
- Skips an element if it is zero.
- If it finds a non-zero element, it swaps it into the next zero position.

### `j` — Next zero position
- Starts at `-1` because the first zero has not been found.
- Stores the index of the first zero.
- Increases after every successful swap because the next zero position is one step ahead.

## Why Does the Second Loop Start at `j + 1`?

The first loop has already found the first zero at index `j`. We do not need to check that same position again, so the next loop starts from `j + 1`.

## Why Is `j` Increased Only After a Swap?

After a non-zero value is swapped into position `j`, that position is correct. The next possible zero position is `j + 1`.

If `nums[i]` is zero, no swap happens and `j` must stay where it is.

## Edge Cases

```python
[1, 2, 3]       # No zeros; unchanged.
[0, 0, 0]       # All zeros; unchanged.
[1, 2, 3, 0, 0] # Zeros already at the end; unchanged.
[0, 1, 2]       # Becomes [1, 2, 0].
```

## Complexity Analysis

- **Time: O(n)** — the first loop scans for the first zero and the second loop scans the remaining elements. Together, they take linear time.
- **Auxiliary Space: O(1)** — swaps happen in the original array; only pointer variables are used.

## Quick Revision Code

```python
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        j = -1

        for i in range(len(nums)):
            if nums[i] == 0:
                j = i
                break

        if j == -1:
            return

        for i in range(j + 1, len(nums)):
            if nums[i] != 0:
                nums[i], nums[j] = nums[j], nums[i]
                j += 1
```

**Remember:** `i` finds non-zero elements, and `j` marks the next zero position. Swap them to move zeros to the end.
