# Check if Array is a Subset of Another Array

## Problem
Given two arrays, `arr1` and `arr2`, check whether every element required by `arr1` is available in `arr2`.

This Hash Map (Dictionary) solution respects duplicate counts: if `arr1` contains a value twice, `arr2` must contain it at least twice.

## Python Solution — Hash Map

```python
class Solution:
    def isSubset(self, arr1, arr2):
        # Step 1: Count the frequency of every number in arr2.
        freq = {}

        for num in arr2:
            if num in freq:
                # Number already exists: increase its count.
                freq[num] = freq[num] + 1
            else:
                # First occurrence: initialize its count to 1.
                freq[num] = 1

        # Step 2: Check whether every element of arr1 is available.
        for num in arr1:
            # Return False if the number is absent or no occurrence remains.
            if num not in freq or freq[num] == 0:
                return False

            # Consume one occurrence so it cannot be reused.
            freq[num] = freq[num] - 1

        # Every element was found with enough occurrences.
        return True
```

## Example 1 — Subset

```python
arr1 = [99, 1000, 500]
arr2 = [1000, 500, 99, 3000]
```

Frequency dictionary built from `arr2`:

```python
{1000: 1, 500: 1, 99: 1, 3000: 1}
```

| Current number | Available count | Action |
|---:|---:|---|
| 99 | 1 | Use it; count becomes 0 |
| 1000 | 1 | Use it; count becomes 0 |
| 500 | 1 | Use it; count becomes 0 |

All elements are found.

**Output:**
```python
True
```

## Example 2 — Not a subset (duplicate count matters)

```python
arr1 = [8, 2, 8, -3, 5]
arr2 = [5, 10, 2, -3, 7, 8, 2, 12]
```

Frequency dictionary:

```python
{5: 1, 10: 1, 2: 2, -3: 1, 7: 1, 8: 1, 12: 1}
```

Dry run:
1. First `8` is available. Use it; its count becomes `0`.
2. `2` is available twice. Use one occurrence; its count becomes `1`.
3. The second `8` is unavailable because its count is now `0`.

**Output:**
```python
False
```

## Why use `or` in the condition?

```python
if num not in freq or freq[num] == 0:
    return False
```

This checks two failure cases:
- The number does not exist in the dictionary.
- The number exists, but no unused occurrence remains.

If either is true, return `False`.

## Why decrease the frequency?

For example:

```python
arr1 = [8, 8]
arr2 = [8]
```

The dictionary starts as `{8: 1}`. The first `8` uses the only available occurrence, reducing its count to `0`. The second `8` cannot be matched, so the result is `False`.

Without decrementing, one occurrence in `arr2` could incorrectly be reused.

## Complexity Analysis

Let `n` be the length of `arr1`, `m` the length of `arr2`, and `u` the number of distinct values in `arr2`.

| Operation | Complexity |
|---|---:|
| Build frequency dictionary from `arr2` | O(m) average |
| Check all elements of `arr1` | O(n) average |
| **Total time** | **O(n + m) average** |
| **Extra space** | **O(u)**, at most O(m) |

Dictionary insertion and lookup take O(1) average time.

## Quick Revision

- Build the frequency dictionary using `arr2`.
- Traverse `arr1` and check whether each number has an available count.
- If a number is missing or its count is zero, return `False`.
- Otherwise, decrement its count.
- If the complete traversal finishes, return `True`.
- Negative numbers work normally as dictionary keys.
- This implementation respects duplicate counts.

**Remember:** Build the frequency map from `arr2`, then consume counts while checking `arr1`.
