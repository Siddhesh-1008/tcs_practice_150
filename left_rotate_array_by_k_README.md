# Left Rotate Array by K Places — Reversal Algorithm

## Problem

Given an array `arr` and an integer `k`, rotate the array to the **left** by `k` positions.

Left rotation means the first element moves to the end in each rotation. After `k` positions, the first `k` elements move to the end while keeping their original relative order.

### Example

```python
arr = [1, 2, 3, 4, 5]
k = 2

# Output:
[3, 4, 5, 1, 2]
```

## What Does Left Rotation Mean?

Original array:

```text
[1, 2, 3, 4, 5]
```

Left rotate once:

```text
[2, 3, 4, 5, 1]
```

Left rotate twice:

```text
[3, 4, 5, 1, 2]
```

The first `k` elements move to the end.

## Approach: Reversal Algorithm

Use three reversals:

1. Reverse the first `k` elements.
2. Reverse the remaining elements.
3. Reverse the complete array.

## Python Code with Detailed Comments

```python
class Solution:
    def leftRotate(self, arr, k):

        # Step 1: Find the number of elements in the array.
        n = len(arr)

        # If the array is empty, there is nothing to rotate.
        if n == 0:
            return arr

        # Step 2: Reduce k if it is greater than the array length.
        # Rotating by n positions returns the array to its original order.
        # Example: 7 % 5 = 2, so 7 rotations are equivalent to 2.
        k = k % n

        # Step 3: Reverse the first k elements.
        # First k elements: [1, 2]
        # Reversed: [2, 1]
        # Array becomes [2, 1, 3, 4, 5].
        arr[:k] = arr[:k][::-1]

        # Step 4: Reverse the remaining elements.
        # Remaining elements: [3, 4, 5]
        # Reversed: [5, 4, 3]
        # Array becomes [2, 1, 5, 4, 3].
        arr[k:] = arr[k:][::-1]

        # Step 5: Reverse the complete array.
        # [2, 1, 5, 4, 3] becomes [3, 4, 5, 1, 2].
        arr.reverse()

        # Return the rotated array.
        return arr
```

## Detailed Dry Run

Input:

```python
arr = [1, 2, 3, 4, 5]
k = 2
```

### Step 1: Find the array length

```python
n = len(arr)
# n = 5
```

### Step 2: Calculate effective k

```python
k = k % n
# k = 2 % 5 = 2
```

### Step 3: Reverse the first k elements

```python
arr[:k] = arr[:k][::-1]
```

- `arr[:k]` selects the first 2 elements: `[1, 2]`.
- `[::-1]` reverses them: `[2, 1]`.
- The assignment puts `[2, 1]` back into the first two positions.

Array after Step 3:

```text
[2, 1, 3, 4, 5]
```

### Step 4: Reverse the remaining elements

```python
arr[k:] = arr[k:][::-1]
```

- `arr[k:]` selects elements from index 2 to the end: `[3, 4, 5]`.
- `[::-1]` reverses them: `[5, 4, 3]`.
- The assignment puts `[5, 4, 3]` back into the remaining positions.

Array after Step 4:

```text
[2, 1, 5, 4, 3]
```

### Step 5: Reverse the complete array

```python
arr.reverse()
```

Array after Step 5:

```text
[3, 4, 5, 1, 2]
```

**Final output: `[3, 4, 5, 1, 2]`**

## Python Slicing Quick Notes

For:

```python
arr = [1, 2, 3, 4, 5]
k = 2
```

| Expression | Meaning | Result |
|---|---|---|
| `arr[:k]` | First 2 elements | `[1, 2]` |
| `arr[k:]` | From index 2 to the end | `[3, 4, 5]` |
| `arr[:k][::-1]` | Reverse the first part | `[2, 1]` |
| `arr[k:][::-1]` | Reverse the remaining part | `[5, 4, 3]` |

`[::-1]` means reverse the selected list.

## Complexity Analysis

- **Time Complexity: O(n)** — the three reversals together process the array a constant number of times.
- **Auxiliary Space:** The reversal algorithm can use O(1) extra space when implemented with in-place two-pointer swaps.
- **Python implementation note:** The slicing expressions `arr[:k][::-1]` and `arr[k:][::-1]` create temporary lists. Therefore, this exact implementation can use O(n) auxiliary space.

## Important Points to Remember

- Left rotation moves the first `k` elements to the end.
- `k = k % n` handles values of `k` greater than the array length.
- `arr[:k]` selects the first `k` elements.
- `arr[k:]` selects the remaining elements.
- `[::-1]` reverses a selected list.
- `arr.reverse()` reverses the original list in-place.

## Quick Revision Code

```python
class Solution:
    def leftRotate(self, arr, k):
        n = len(arr)

        if n == 0:
            return arr

        k = k % n

        arr[:k] = arr[:k][::-1]
        arr[k:] = arr[k:][::-1]
        arr.reverse()

        return arr
```

**Left rotation reversal order:** first `k` elements → remaining elements → complete array.
