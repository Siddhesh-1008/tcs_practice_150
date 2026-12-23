# LeetCode 189 — Rotate Array (Right Rotation)

## Problem
Given an integer array `nums`, rotate it to the **right** by `k` steps. In a right rotation, the last element moves to the beginning.

Example:
```python
nums = [1, 2, 3, 4, 5, 6, 7]
k = 3
# Output: [5, 6, 7, 1, 2, 3, 4]
```

## Reversal Algorithm

Three steps:
1. Reverse the complete array.
2. Reverse the first `k` elements.
3. Reverse the remaining elements.

## Python Code with Comments

```python
class Solution:
    def rotate(self, nums: list[int], k: int) -> None:

        # Find the number of elements in the array.
        n = len(nums)

        # If k is larger than n, full rotations do not change the array.
        # Keep only the effective number of rotations.
        k = k % n

        # Step 1: Reverse the complete array.
        # [1, 2, 3, 4, 5, 6, 7]
        # becomes [7, 6, 5, 4, 3, 2, 1].
        nums.reverse()

        # Step 2: Reverse the first k elements.
        # First k elements: [7, 6, 5]
        # Reversed: [5, 6, 7]
        # Array becomes [5, 6, 7, 4, 3, 2, 1].
        nums[:k] = nums[:k][::-1]

        # Step 3: Reverse the remaining elements.
        # Remaining elements: [4, 3, 2, 1]
        # Reversed: [1, 2, 3, 4]
        # Array becomes [5, 6, 7, 1, 2, 3, 4].
        nums[k:] = nums[k:][::-1]

        # LeetCode expects in-place modification.
        # Do not return a new list.
```

## Detailed Dry Run

Input:
```python
nums = [1, 2, 3, 4, 5, 6, 7]
k = 3
```

### Step 1: Find n and effective k
```python
n = len(nums)  # 7
k = k % n      # 3 % 7 = 3
```

### Step 2: Reverse the complete array
```python
nums.reverse()
```
Before: `[1, 2, 3, 4, 5, 6, 7]`  
After:  `[7, 6, 5, 4, 3, 2, 1]`

### Step 3: Reverse the first k elements
```python
nums[:k] = nums[:k][::-1]
```
- `nums[:k]` selects the first 3 elements: `[7, 6, 5]`.
- `[::-1]` reverses them: `[5, 6, 7]`.
- Assignment replaces the first 3 positions.

Array: `[5, 6, 7, 4, 3, 2, 1]`

### Step 4: Reverse the remaining elements
```python
nums[k:] = nums[k:][::-1]
```
- `nums[k:]` selects from index 3 to the end: `[4, 3, 2, 1]`.
- `[::-1]` reverses them: `[1, 2, 3, 4]`.
- Assignment replaces the remaining positions.

Array: `[5, 6, 7, 1, 2, 3, 4]`

**Final output:** `[5, 6, 7, 1, 2, 3, 4]`

## Example 2

Input:
```python
nums = [-1, -100, 3, 99]
k = 2
```

| Step | Array |
|---|---|
| Original | `[-1, -100, 3, 99]` |
| Reverse complete array | `[99, 3, -100, -1]` |
| Reverse first 2 | `[3, 99, -100, -1]` |
| Reverse remaining | `[3, 99, -1, -100]` |

Output: `[3, 99, -1, -100]`

## Python Slicing Quick Notes

For `nums = [1, 2, 3, 4, 5]` and `k = 2`:

| Expression | Meaning | Result |
|---|---|---|
| `nums[:k]` | First 2 elements | `[1, 2]` |
| `nums[k:]` | From index 2 to the end | `[3, 4, 5]` |
| `nums[:k][::-1]` | First part reversed | `[2, 1]` |
| `nums[k:][::-1]` | Remaining part reversed | `[5, 4, 3]` |

`[::-1]` means reverse the selected list.

## Complexity

- **Time:** O(n), because the array is reversed three times.
- **Auxiliary space:** The reversal algorithm can be O(1) when implemented with in-place two-pointer swaps.
- **Python note:** The slicing expressions `nums[:k][::-1]` and `nums[k:][::-1]` create temporary lists, so this exact Python implementation can use O(n) extra space.

## Important Revision Points

- LeetCode 189 asks for **right rotation**.
- Right rotation moves the last `k` elements to the beginning.
- `k = k % n` handles large values of `k`.
- `nums.reverse()` reverses the original list in-place.
- `nums[:k]` selects the first `k` elements.
- `nums[k:]` selects the remaining elements.
- `[::-1]` reverses a list or slice.
- Modify `nums` directly; LeetCode expects no returned list.

## Quick Revision Code

```python
class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        n = len(nums)
        k = k % n

        nums.reverse()
        nums[:k] = nums[:k][::-1]
        nums[k:] = nums[k:][::-1]
```

**Right rotation reversal order:** complete array → first `k` elements → remaining elements.
