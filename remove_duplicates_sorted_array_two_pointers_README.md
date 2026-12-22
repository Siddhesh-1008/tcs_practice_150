# Remove Duplicates from Sorted Array — Two Pointers

## 1. Problem

Given an integer array `nums` sorted in non-decreasing order, remove duplicates **in-place** so that each distinct value appears once.

Return `k`, the number of unique elements. The first `k` positions of `nums` must contain the unique values in their original sorted order. Values after index `k - 1` do not matter.

### Example

```python
nums = [-30, -30, 0, 0, 10, 20, 30, 30]
```

After removing duplicates, the first five positions should be:

```text
[-30, 0, 10, 20, 30, _, _, _]
```

Return `5`.

## 2. What does sorted mean?

The array is sorted in non-decreasing order. This means each next element is either equal to or greater than the previous element.

So duplicates are next to each other:

```text
[-30, -30, 0, 0, 10, 20, 30, 30]
```

That is why we can compare elements using two pointers.

## 3. Two Pointer Approach

We use two pointers:

- `i`: points to the index of the last unique element found.
- `j`: moves through the array to find the next unique element.

### Main idea

1. The first element is always unique, so start with `i = 0`.
2. Start `j` from index `1`.
3. Compare `nums[j]` with `nums[i]`.
4. If they are equal, the current value is a duplicate. Do nothing.
5. If they are different, a new unique value is found:
   - Move `i` one position forward.
   - Copy `nums[j]` into `nums[i]`.
6. Return `i + 1`, because `i` is an index and the count is one more than the index.

## 4. Python Code with Detailed Comments

```python
class Solution:
    def removeDuplicates(self, nums):

        # If there is only one element, it is already unique.
        # Example: [5] has one unique element.
        if len(nums) == 1:
            return 1

        # i points to the position of the last unique element.
        # The first element is unique, so start at index 0.
        i = 0

        # j checks the remaining elements, starting from index 1.
        for j in range(1, len(nums)):

            # Compare the current element with the last unique element.
            if nums[j] != nums[i]:

                # A new unique element is found.
                # Move i to the next position where it should be stored.
                i += 1

                # Copy the new unique element to position i.
                nums[i] = nums[j]

            # If nums[j] == nums[i], it is a duplicate.
            # We do not move i and do not copy anything.

        # i is an index, so the number of unique elements is i + 1.
        return i + 1
```

## 5. Detailed Dry Run

Input:

```python
nums = [-30, -30, 0, 0, 10, 20, 30, 30]
```

Initially:

```text
i = 0
nums[i] = -30
```

`j` starts from index 1.

| `j` | `nums[j]` | `nums[i]` before check | Are they different? | Action | `i` after |
|---:|---:|---:|---|---|---:|
| 1 | -30 | -30 | No | Duplicate; ignore | 0 |
| 2 | 0 | -30 | Yes | `i = 1`, `nums[1] = 0` | 1 |
| 3 | 0 | 0 | No | Duplicate; ignore | 1 |
| 4 | 10 | 0 | Yes | `i = 2`, `nums[2] = 10` | 2 |
| 5 | 20 | 10 | Yes | `i = 3`, `nums[3] = 20` | 3 |
| 6 | 30 | 20 | Yes | `i = 4`, `nums[4] = 30` | 4 |
| 7 | 30 | 30 | No | Duplicate; ignore | 4 |

After the loop, the array begins with:

```text
[-30, 0, 10, 20, 30, ...]
```

Return:

```python
i + 1
# 4 + 1 = 5
```

**Output: `5`**

## 6. Why Do We Use `i + 1`?

Array indexes start at 0, but the number of elements starts at 1.

For example, if the unique values are stored at indexes:

```text
Index:  0   1   2   3   4
Value: -30  0  10  20  30
```

The last unique element is at index `4`, but there are `5` unique elements.

Therefore, return `i + 1`.

## 7. Why Does This Work?

Because the array is sorted, equal values are adjacent.

- If `nums[j] == nums[i]`, the current value is a duplicate of the last unique value.
- If `nums[j] != nums[i]`, it must be the next distinct value because the array is sorted.
- We write that value into the next available unique position.

This keeps the unique values at the beginning of the same array without creating another array.

## 8. Edge Cases

| Input | First unique values | Return |
|---|---|---:|
| `[5]` | `[5]` | 1 |
| `[1, 1, 1]` | `[1]` | 1 |
| `[1, 2, 3]` | `[1, 2, 3]` | 3 |
| `[-2, -2, 0, 0, 4]` | `[-2, 0, 4]` | 3 |
| `[-30, -30, 0, 0, 10, 20, 30, 30]` | `[-30, 0, 10, 20, 30]` | 5 |

## 9. Complexity Analysis

- **Time Complexity: `O(n)`** — pointer `j` traverses the array once.
- **Extra Space Complexity: `O(1)`** — only two pointers are used; no extra array or set is created.

## 10. Quick Revision

```python
i = 0

for j in range(1, len(nums)):
    if nums[j] != nums[i]:
        i += 1
        nums[i] = nums[j]

return i + 1
```

Remember:

- `i` tracks the last unique element.
- `j` searches for the next unique element.
- If values are equal, skip the duplicate.
- If values differ, move `i` and copy the new value.
- Return `i + 1` because indexes start from zero.
