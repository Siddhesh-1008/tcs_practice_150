# Union of Two Sorted Arrays — Two Pointers

## Problem
Given two sorted arrays `nums1` and `nums2`, return their union: all distinct values from either array, in ascending order.

### Example 1
```python
nums1 = [1, 2, 3, 4, 5]
nums2 = [1, 2, 7]
# Output: [1, 2, 3, 4, 5, 7]
```

### Example 2
```python
nums1 = [3, 4, 6, 7, 9, 9]
nums2 = [1, 5, 7, 8, 8]
# Output: [1, 3, 4, 5, 6, 7, 8, 9]
```

## Optimal approach: Two Pointers

- `i` points to the current element in `nums1`.
- `j` points to the current element in `nums2`.
- `union` stores unique values in ascending order.
- Compare the two current values, append the smaller one if it is not already the last value, then move the pointer for that array.
- When one array finishes, process the remaining values in the other array.

## Fully commented Python code

```python
class Solution:
    def unionArray(self, nums1, nums2):

        # i points to the current element of nums1
        i = 0

        # j points to the current element of nums2
        j = 0

        # Stores unique elements from both arrays
        union = []

        # Continue while both arrays still have elements
        while i < len(nums1) and j < len(nums2):

            # If the current element in nums1 is smaller
            # than or equal to the current element in nums2
            if nums1[i] <= nums2[j]:

                # Add it only if union is empty or
                # its last element is different
                if len(union) == 0 or union[-1] != nums1[i]:
                    union.append(nums1[i])

                # Move to the next element in nums1
                i += 1

            else:
                # nums2[j] is smaller than nums1[i]

                # Add it only if it is not a duplicate
                if len(union) == 0 or union[-1] != nums2[j]:
                    union.append(nums2[j])

                # Move to the next element in nums2
                j += 1

        # Process remaining elements of nums1, if any
        while i < len(nums1):

            # Skip the value if it is already the last union value
            if len(union) == 0 or union[-1] != nums1[i]:
                union.append(nums1[i])

            # Move to the next element in nums1
            i += 1

        # Process remaining elements of nums2, if any
        while j < len(nums2):

            # Skip the value if it is already the last union value
            if len(union) == 0 or union[-1] != nums2[j]:
                union.append(nums2[j])

            # Move to the next element in nums2
            j += 1

        # Return the sorted list of distinct elements
        return union
```

## Understanding `union[-1]`

Python negative indexing accesses elements from the end of a list.

```python
union = [1, 2, 3, 4]

print(union[0])   # 1: first element
print(union[1])   # 2: second element
print(union[-1])  # 4: last element
print(union[-2])  # 3: second-last element
```

In the condition:

```python
if len(union) == 0 or union[-1] != nums1[i]:
    union.append(nums1[i])
```

- `len(union) == 0`: the result list is empty, so the first value can be added.
- `union[-1]`: gets the last value already added.
- `union[-1] != nums1[i]`: checks whether the current value differs from the last added value.
- `or`: if either condition is true, append the value. Python short-circuits `or`, so it does not evaluate `union[-1]` when the list is empty.

Example:

```python
union = [1, 2, 3]
num = 3

# union[-1] is 3
# 3 != 3 is False, so 3 is not appended again.
```

If `num = 4`, then `3 != 4` is True, so 4 is appended.

## Dry run — Example 1

Input:

```python
nums1 = [1, 2, 3, 4, 5]
nums2 = [1, 2, 7]
```

Initially: `i = 0`, `j = 0`, `union = []`.

| Step | `nums1[i]` | `nums2[j]` | Action | `union` |
|---:|---:|---:|---|---|
| 1 | 1 | 1 | Add 1; move `i` | `[1]` |
| 2 | 2 | 1 | Skip duplicate 1; move `j` | `[1]` |
| 3 | 2 | 2 | Add 2; move `i` | `[1, 2]` |
| 4 | 3 | 2 | Skip duplicate 2; move `j` | `[1, 2]` |
| 5 | 3 | 7 | Add 3; move `i` | `[1, 2, 3]` |
| 6 | 4 | 7 | Add 4; move `i` | `[1, 2, 3, 4]` |
| 7 | 5 | 7 | Add 5; move `i` | `[1, 2, 3, 4, 5]` |

Now `nums1` is finished. The remaining loop for `nums2` adds 7.

Final output:
```python
[1, 2, 3, 4, 5, 7]
```

## Dry run — Example 2

Input:

```python
nums1 = [3, 4, 6, 7, 9, 9]
nums2 = [1, 5, 7, 8, 8]
```

| Values compared | Action | `union` after action |
|---|---|---|
| 3 and 1 | Add 1; move `j` | `[1]` |
| 3 and 5 | Add 3; move `i` | `[1, 3]` |
| 4 and 5 | Add 4; move `i` | `[1, 3, 4]` |
| 6 and 5 | Add 5; move `j` | `[1, 3, 4, 5]` |
| 6 and 7 | Add 6; move `i` | `[1, 3, 4, 5, 6]` |
| 7 and 7 | Add 7; move `i` | `[1, 3, 4, 5, 6, 7]` |
| 9 and 7 | Skip duplicate 7; move `j` | `[1, 3, 4, 5, 6, 7]` |
| 9 and 8 | Add 8; move `j` | `[1, 3, 4, 5, 6, 7, 8]` |
| 9 and 8 | Skip duplicate 8; move `j` | `[1, 3, 4, 5, 6, 7, 8]` |

Now `nums2` is finished. The remaining values in `nums1` are 9 and 9. The first 9 is added; the second is skipped as a duplicate.

Final output:
```python
[1, 3, 4, 5, 6, 7, 8, 9]
```

## Important Python concepts

| Code | Meaning |
|---|---|
| `len(nums1)` | Number of elements in the first array |
| `i < len(nums1)` | Checks that `i` is a valid position in `nums1` |
| `union.append(x)` | Adds `x` to the end of the result list |
| `union[-1]` | Gets the last element in `union` |
| `union[-1] != x` | Checks whether `x` differs from the last added value |
| `i += 1` | Moves the first pointer forward |
| `j += 1` | Moves the second pointer forward |

## Common mistakes to avoid

1. **Wrong empty-list check**

   Correct:
   ```python
   len(union) == 0 or union[-1] != nums1[i]
   ```
   Do not use `len(union) != 0 or ...`, because then `union[-1]` may be evaluated when the list is empty.

2. **Using the wrong array with a pointer**
   - `i` belongs to `nums1`, so use `nums1[i]`.
   - `j` belongs to `nums2`, so use `nums2[j]`.

3. **Forgetting to move a pointer**

   Increment the relevant pointer even when the current value is a duplicate. Otherwise, the loop can get stuck.

4. **Forgetting remaining elements**

   Once one array is finished, the other array may still contain values. The two final `while` loops process them.

## Complexity analysis

Let `n` be the length of `nums1` and `m` be the length of `nums2`.

| Complexity | Value | Reason |
|---|---|---|
| Time | `O(n + m)` | Each pointer moves through its array at most once |
| Auxiliary space | `O(1)` | Fixed number of variables, excluding output |
| Output space | `O(n + m)` worst case | The union can contain all values if they are distinct |

## Quick revision

Remember these three steps:

1. **Compare:** Compare `nums1[i]` and `nums2[j]`.
2. **Add unique:** Append the smaller value only if it differs from `union[-1]` (or the union is empty).
3. **Move:** Increment the pointer for the array from which the value was taken.

**Key idea:** Since both arrays are sorted, the next smallest union element is always at one of the two current pointer positions.
