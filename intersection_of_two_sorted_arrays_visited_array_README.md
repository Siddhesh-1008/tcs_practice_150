# Intersection of Two Sorted Arrays — Visited Array Approach

## Problem

Given two sorted arrays `nums1` and `nums2`, return their intersection.

- An element must be present in both arrays.
- Each element appears in the result as many times as the minimum number of times it appears in the two arrays.
- The result remains sorted because both input arrays are sorted.

### Example 1

```python
nums1 = [1, 2, 2, 3, 5]
nums2 = [1, 2, 7]

# Output: [1, 2]
```

### Example 2

```python
nums1 = [2, 2, 2]
nums2 = [2, 2]

# Output: [2, 2]
```

---

## Approach: Brute Force with a Visited Array

We use:
- `ans` to store common elements.
- `vis` to track which positions in `nums2` have already been matched.
- `i` to traverse `nums1`.
- `j` to traverse `nums2`.

For each element in `nums1`, search `nums2` for an equal element whose position has not been used. When a match is found, append it, mark that position as visited, and stop searching for the current `nums1[i]`.

Because `nums2` is sorted, if `nums2[j] > nums1[i]`, we can stop the inner loop: every later value in `nums2` will be at least as large, so no equal value can appear later.

## Fully commented Python code

```python
class Solution:
    def intersectionArray(self, nums1, nums2):

        # Store common elements
        ans = []

        # Create visited array for nums2
        # Initially all positions are marked as 0 (not used)
        vis = [0] * len(nums2)

        # Traverse the first array using i
        for i in range(len(nums1)):

            # Traverse the second array using j
            for j in range(len(nums2)):

                # Check whether both elements are equal
                # and the current position of nums2 is not used
                if nums1[i] == nums2[j] and vis[j] == 0:

                    # Add the common element to the answer
                    ans.append(nums1[i])

                    # Mark this position as visited
                    # 1 means this position has already been used
                    vis[j] = 1

                    # Stop searching for the current nums1[i]
                    break

                # Since nums2 is sorted:
                # If nums2[j] is greater than nums1[i],
                # no matching element can exist further
                if nums2[j] > nums1[i]:
                    break

        # Return the final intersection array
        return ans
```

## Understanding the important conditions

### 1. `nums1[i] == nums2[j] and vis[j] == 0`

Both values must be equal, and the position in `nums2` must not have been used already.

### 2. `vis[j] = 1`

After using a position in `nums2`, mark it as visited. This prevents the same occurrence from being matched again.

### 3. `break`

Once a match is found for the current `nums1[i]`, stop the inner loop. Move on to the next element of `nums1`.

### 4. `if nums2[j] > nums1[i]: break`

This early stop is valid only because `nums2` is sorted. Once its current value is greater than `nums1[i]`, all later values are also greater, so no later value can match `nums1[i]`.

Do not use this early-break condition if `nums2` is unsorted.

## Dry run — Example 1

Input:

```python
nums1 = [1, 2, 2, 3, 5]
nums2 = [1, 2, 7]
```

Initial state:

```python
ans = []
vis = [0, 0, 0]
```

| Current `nums1[i]` | Current `nums2[j]` | Action | `ans` |
|---:|---:|---|---|
| 1 | 1 | Match; append 1, mark visited, break | `[1]` |
| 2 | 1 | 1 is smaller; continue | `[1]` |
| 2 | 2 | Match; append 2, mark visited, break | `[1, 2]` |
| 2 (next) | 1, then 2 | Both positions are already used; reach 7, then break | `[1, 2]` |
| 3 | 1, then 2, then 7 | 7 is greater; break | `[1, 2]` |
| 5 | 1, then 2, then 7 | 7 is greater; break | `[1, 2]` |

Final output:

```python
[1, 2]
```

## Dry run — Example 2

Input:

```python
nums1 = [2, 2, 2]
nums2 = [2, 2]
```

Initial state:

```python
ans = []
vis = [0, 0]
```

| Current value in `nums1` | Matching `nums2` position | Action | `vis` | `ans` |
|---|---|---|---|---|
| First 2 | `nums2[0]` | Append 2; mark position 0 | `[1, 0]` | `[2]` |
| Second 2 | `nums2[1]` | Append 2; mark position 1 | `[1, 1]` | `[2, 2]` |
| Third 2 | No unused matching position | Do not append | `[1, 1]` | `[2, 2]` |

Final output:

```python
[2, 2]
```

This demonstrates the minimum-frequency rule: the result contains two 2s because `nums1` contains three and `nums2` contains two.

## Important Python concepts

| Code | Meaning |
|---|---|
| `len(nums2)` | Number of elements in `nums2` |
| `[0] * len(nums2)` | Creates a zero-filled list with the same length as `nums2` |
| `range(len(nums1))` | Generates indices from 0 to `len(nums1) - 1` |
| `vis[j] == 0` | Checks whether position `j` has not been used |
| `vis[j] = 1` | Marks position `j` as used |
| `ans.append(nums1[i])` | Adds the matching value to the answer |
| `break` | Stops the current inner loop |

## Common mistakes to avoid

1. **Forgetting the visited check:** A position in `nums2` could be reused.
2. **Forgetting `vis[j] = 1`:** The matched position would remain available.
3. **Forgetting `break`:** The current value in `nums1` could continue searching after a match.
4. **Using the early-break condition on unsorted data:** `nums2[j] > nums1[i]` only guarantees that later values are greater when `nums2` is sorted.

## Complexity analysis

Let `n = len(nums1)` and `m = len(nums2)`.

- **Time:** O(n × m) worst case. The outer loop runs up to `n` times and the inner loop can inspect up to `m` positions.
- **Visited-array space:** O(m).
- **Output space:** O(min(n, m)).

The early `break` can reduce comparisons on some inputs, but the worst-case time complexity remains O(n × m).

## Difference from other intersection problems

| Problem | Requirement |
|---|---|
| Intersection of Two Sorted Arrays | Common values, with duplicates up to minimum frequency |
| LeetCode 349 — Intersection of Two Arrays | Common values must be unique |
| LeetCode 350 — Intersection of Two Arrays II | Common values with duplicates up to minimum frequency |

## Quick revision

1. Traverse `nums1` using `i`.
2. Search `nums2` using `j`.
3. If values match and `vis[j] == 0`, append the value.
4. Mark `vis[j] = 1` and `break`.
5. If `nums2[j] > nums1[i]`, break because `nums2` is sorted.

**Key idea:** `vis` prevents reusing an occurrence in `nums2`; the sorted-array early break avoids searching values that are already too large.
