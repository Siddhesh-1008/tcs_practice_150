# LeetCode 88 — Merge Sorted Array

## Problem

You are given two sorted arrays:

- `arr1` contains `m` valid elements followed by `n` empty spaces (zero placeholders).
- `arr2` contains `n` valid elements.

Merge the valid elements of both arrays in sorted order and store the result in `arr1`.

### Example

**Input**
```python
arr1 = [1, 3, 5, 0, 0, 0]
m = 3
arr2 = [2, 4, 6]
n = 3
```

**Output**
```python
[1, 2, 3, 4, 5, 6]
```

The zeroes at the end of `arr1` are placeholders, not valid input elements.

---

## Approach: Brute Force Using a Third Array

Create a temporary array `arr3`. Use two pointers to compare the valid elements of `arr1` and `arr2`. Append the smaller element to `arr3` and move the pointer of the array from which the element was taken.

When one array is exhausted, append all remaining elements from the other array. Finally, copy the sorted result from `arr3` back into `arr1`.

## Python Code (fully commented)

```python
class Solution:
    def merge(self, arr1, m, arr2, n):

        # Pointer for the first array
        left = 0

        # Pointer for the second array
        right = 0

        # Temporary array to store merged sorted elements
        arr3 = []

        # Compare elements while both arrays have elements remaining
        while left < m and right < n:

            # If the current element in arr1 is smaller or equal,
            # append it to arr3 and move the arr1 pointer
            if arr1[left] <= arr2[right]:
                arr3.append(arr1[left])
                left = left + 1

            # Otherwise, append the current element from arr2
            # and move the arr2 pointer
            else:
                arr3.append(arr2[right])
                right = right + 1

        # Append any remaining valid elements from arr1
        while left < m:
            arr3.append(arr1[left])
            left = left + 1

        # Append any remaining elements from arr2
        while right < n:
            arr3.append(arr2[right])
            right = right + 1

        # Copy all m+n sorted elements back into arr1
        for i in range(m + n):
            arr1[i] = arr3[i]

        # LeetCode 88 checks arr1 after modification.
        # Returning arr1 is optional.
        return arr1
```

---

## Dry Run

Initial values:

```python
arr1 = [1, 3, 5, 0, 0, 0]
m = 3
arr2 = [2, 4, 6]
n = 3
```

Initially:

```text
left  = 0
right = 0
arr3  = []
```

Only the first `m` elements of `arr1` are valid: `[1, 3, 5]`.

### Step 1: Compare and append

| Step | Comparison | Appended | `arr3` after append | Pointer moved |
|---:|---|---:|---|---|
| 1 | 1 vs 2 | 1 | `[1]` | `left` → 1 |
| 2 | 3 vs 2 | 2 | `[1, 2]` | `right` → 1 |
| 3 | 3 vs 4 | 3 | `[1, 2, 3]` | `left` → 2 |
| 4 | 5 vs 4 | 4 | `[1, 2, 3, 4]` | `right` → 2 |
| 5 | 5 vs 6 | 5 | `[1, 2, 3, 4, 5]` | `left` → 3 |

Now `left == m`, so all valid elements from `arr1` have been processed.

### Step 2: Append remaining elements

`arr2` still has `6` at index `2`. The second remaining-elements loop appends it:

```python
arr3 = [1, 2, 3, 4, 5, 6]
```

### Step 3: Copy `arr3` into `arr1`

```python
for i in range(m + n):
    arr1[i] = arr3[i]
```

Final result:

```python
arr1 = [1, 2, 3, 4, 5, 6]
```

---

## Why Are There Three `while` Loops?

1. **First loop:** Compares the current elements of both arrays and appends the smaller one.
2. **Second loop:** Appends any remaining valid elements from `arr1`.
3. **Third loop:** Appends any remaining elements from `arr2`.

The first loop stops when either array is exhausted. The remaining loops ensure that no elements are missed.

## Important Points to Remember

- `left` accesses `arr1[left]`.
- `right` accesses `arr2[right]`.
- Use `left < m`, not `left < len(arr1)`, because only the first `m` positions of `arr1` contain valid input elements.
- Use `right < n` to stay within the valid elements of `arr2`.
- `arr3` stores the complete sorted result.
- Copy exactly `m + n` elements back into `arr1`.
- The `<=` comparison handles equal values correctly; duplicates are retained.

## Complexity Analysis

Let `m` be the number of valid elements in `arr1` and `n` be the number of elements in `arr2`.

| Complexity | Value | Explanation |
|---|---|---|
| Time | `O(m + n)` | Every element is appended once and copied once. |
| Auxiliary Space | `O(m + n)` | The temporary array `arr3` stores all elements. |

## Quick Revision

```text
1. Initialize left = 0 and right = 0.
2. Create an empty temporary array arr3.
3. Compare arr1[left] and arr2[right].
4. Append the smaller element and move its pointer.
5. Append the remaining elements from either array.
6. Copy arr3 back into arr1.
```

**Pattern:** Two Pointers + Temporary Array  
**Technique:** Brute Force / Extra Array  
**Problem:** LeetCode 88 — Merge Sorted Array
