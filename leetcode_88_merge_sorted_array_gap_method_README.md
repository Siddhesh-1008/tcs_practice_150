# LeetCode 88 — Merge Sorted Array (Gap Method)

## Problem

You are given two sorted arrays:

- `arr1` has `m` valid elements followed by `n` empty spaces.
- `arr2` has `n` valid elements.

Merge all valid elements in sorted order and store the final result in `arr1`.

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

The zeroes at the end of `arr1` are placeholders. They are not part of the original sorted input.

---

## Approach: Gap Method

The Gap Method treats the valid elements of `arr1` and all elements of `arr2` as one logical array of length `m + n`.

Instead of creating a third array, we compare elements that are separated by a gap:

1. Start with a gap equal to the ceiling of half the total length.
2. Compare elements at `left` and `right`, where `right = left + gap`.
3. Swap them if the left element is greater.
4. Move both pointers one position forward.
5. Reduce the gap using ceiling division until the gap reaches `1`.
6. After the final pass, copy the sorted elements from `arr2` into the empty positions at the end of `arr1`.

Because the two physical arrays form one logical array, each comparison has three possible cases.

## Python Code (fully commented)

```python
class Solution:
    def merge(self, arr1, m, arr2, n):

        # Total number of valid elements in both arrays
        length = m + n

        # Calculate the initial gap using ceiling division
        # Example: length = 6, gap = 3
        gap = (length // 2) + (length % 2)

        # Continue until the gap becomes 0
        while gap > 0:

            # Initialize the two pointers
            left = 0
            right = left + gap

            # Compare elements while right is within total length
            while right < length:

                # CASE 1:
                # Both left and right pointers are in arr1
                if left < m and right < m:

                    # If the left element is greater, swap them
                    if arr1[left] > arr1[right]:
                        arr1[left], arr1[right] = arr1[right], arr1[left]

                # CASE 2:
                # Left pointer is in arr1 and right pointer is in arr2
                elif left < m and right >= m:

                    # right-m converts the logical index into an arr2 index
                    if arr1[left] > arr2[right - m]:
                        arr1[left], arr2[right - m] = (
                            arr2[right - m], arr1[left]
                        )

                # CASE 3:
                # Both left and right pointers are in arr2
                else:

                    # Convert both logical indices into arr2 indices
                    if arr2[left - m] > arr2[right - m]:
                        arr2[left - m], arr2[right - m] = (
                            arr2[right - m], arr2[left - m]
                        )

                # Move both pointers one position forward
                left = left + 1
                right = right + 1

            # If gap is 1, this was the final comparison pass
            if gap == 1:
                break

            # Reduce the gap using ceiling division
            gap = (gap // 2) + (gap % 2)

        # Copy the sorted arr2 elements into the empty positions of arr1
        for i in range(n):
            arr1[m + i] = arr2[i]

        # LeetCode 88 checks arr1 after modification; return is optional
        return arr1
```

---

## Dry Run

### Initial arrays

```python
arr1 = [1, 3, 5, 0, 0, 0]
m = 3

arr2 = [2, 4, 6]
n = 3
```

Think of the valid elements as one logical array:

```text
Logical index:  0  1  2  3  4  5
Value:          1  3  5  2  4  6
Array:         arr1 arr1 arr1 arr2 arr2 arr2
```

### Pass 1 — Gap = 3

Initially, `left = 0` and `right = 3`.

| Left index | Right index | Values compared | Action |
|---:|---:|---|---|
| 0 | 3 | 1 vs 2 | No swap |
| 1 | 4 | 3 vs 4 | No swap |
| 2 | 5 | 5 vs 6 | No swap |

Reduce the gap:

```python
gap = (3 // 2) + (3 % 2)  # 2
```

### Pass 2 — Gap = 2

| Left index | Right index | Values compared | Action |
|---:|---:|---|---|
| 0 | 2 | 1 vs 5 | No swap |
| 1 | 3 | 3 vs 2 | Swap |
| 2 | 4 | 5 vs 4 | Swap |
| 3 | 5 | 3 vs 6 | No swap |

After this pass, the arrays are:

```python
arr1 = [1, 2, 4, 0, 0, 0]
arr2 = [3, 5, 6]
```

Reduce the gap to `1`.

### Pass 3 — Gap = 1

| Left index | Right index | Values compared | Action |
|---:|---:|---|---|
| 0 | 1 | 1 vs 2 | No swap |
| 1 | 2 | 2 vs 4 | No swap |
| 2 | 3 | 4 vs 3 | Swap |
| 3 | 4 | 4 vs 5 | No swap |
| 4 | 5 | 5 vs 6 | No swap |

After the final comparison pass:

```python
arr1 = [1, 2, 3, 0, 0, 0]
arr2 = [4, 5, 6]
```

### Final step — Copy arr2 into arr1

```python
for i in range(n):
    arr1[m + i] = arr2[i]
```

Final result:

```python
arr1 = [1, 2, 3, 4, 5, 6]
```

---

## Understanding the Three Cases

The combined logical array has `m + n` positions, but the elements are stored in two separate Python lists.

| Case | Condition | Elements compared |
|---|---|---|
| 1 | `left < m and right < m` | `arr1[left]` and `arr1[right]` |
| 2 | `left < m and right >= m` | `arr1[left]` and `arr2[right - m]` |
| 3 | Both pointers are in `arr2` | `arr2[left - m]` and `arr2[right - m]` |

### Why do we subtract `m`?

The logical combined array starts `arr2` at index `m`. To convert a logical index into an actual index inside `arr2`, subtract `m`.

Example:

```python
m = 3
right = 4

arr2_index = right - m
           = 4 - 3
           = 1
```

So logical index `4` corresponds to `arr2[1]`.

---

## Important Points to Remember

- `length = m + n` is the total number of valid elements.
- Initial gap is calculated using ceiling division: `(length // 2) + (length % 2)`.
- `left` starts at `0`, and `right` starts at `left + gap`.
- Compare and swap only when the left element is greater.
- There are three cases: both pointers in `arr1`, one in each array, or both in `arr2`.
- Subtract `m` to convert a combined logical index into an `arr2` index.
- Reduce the current gap with `(gap // 2) + (gap % 2)`. Do not calculate the next gap from `length`, because that would not reduce it.
- After the gap passes finish, copy `arr2` into the empty positions of `arr1`.
- For LeetCode 88, the important result is the modified `arr1`; a return statement is optional.

## Complexity Analysis

Let `L = m + n`.

| Complexity | Value | Explanation |
|---|---|---|
| Time | `O(L log L)` | There are logarithmically many gap passes, and each pass scans the combined logical array. |
| Auxiliary Space | `O(1)` | Elements are swapped in the two input arrays; no third array is created. |

The Gap Method is an in-place alternative. The standard optimal three-pointer solution for LeetCode 88 runs in `O(m + n)` time.

## Quick Revision

```text
1. Calculate length = m + n.
2. Set the initial gap to ceil(length / 2).
3. Set left = 0 and right = left + gap.
4. Compare the two logical positions.
5. Handle the correct array case and swap if needed.
6. Move both pointers forward.
7. Reduce the gap using ceil(gap / 2).
8. Stop after completing the gap = 1 pass.
9. Copy arr2 into the empty positions of arr1.
```

**Pattern:** Two Pointers  
**Technique:** Gap Method / In-place sorting  
**Problem:** LeetCode 88 — Merge Sorted Array
