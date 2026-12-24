# LeetCode 349 — Intersection of Two Arrays

## Problem
Given two integer arrays, return their intersection. Every value in the result must be unique. The input arrays do not need to be sorted, and the result can be in any order.

### Example 1
```python
nums1 = [1, 2, 2, 1]
nums2 = [2, 2]
# Output: [2]
```

### Example 2
```python
nums1 = [4, 9, 5]
nums2 = [9, 4, 9, 8, 4]
# Output: [9, 4]  # [4, 9] is also accepted
```

## Approach: Brute Force with a Visited Array

- `ans` stores common unique values.
- `vis` tracks which positions in `nums2` have already been matched.
- The outer loop traverses `nums1`; the inner loop searches `nums2`.
- When a match is found, append it if it is not already in `ans`, mark the matched position visited, and stop the inner loop.

## Fully commented Python code

```python
class Solution:
    def intersection(self, nums1, nums2):

        # Store common unique elements
        ans = []

        # Create visited array for nums2
        # Initially all positions are unused (0)
        vis = [0] * len(nums2)

        # Traverse first array
        for i in range(len(nums1)):

            # Traverse second array
            for j in range(len(nums2)):

                # Check three conditions:
                # 1. Both elements must be equal
                # 2. nums2[j] must not be used already
                # 3. Element must not already exist in ans
                if (nums1[i] == nums2[j]
                    and vis[j] == 0
                    and nums1[i] not in ans):

                    # Add common unique element
                    ans.append(nums1[i])

                    # Mark this position as visited
                    vis[j] = 1

                    # Stop searching for current nums1[i]
                    break

        # Return unique common elements
        return ans
```

## Understanding the conditions

```python
if (nums1[i] == nums2[j]
    and vis[j] == 0
    and nums1[i] not in ans):
```

All three conditions must be true:

| Condition | Meaning |
|---|---|
| `nums1[i] == nums2[j]` | Current values are equal |
| `vis[j] == 0` | This position in `nums2` has not been used |
| `nums1[i] not in ans` | This value is not already in the answer |

### Why `vis[j] == 0`?

It prevents reusing the same position in `nums2`. After a match, `vis[j] = 1` marks that position as used.

### Why `nums1[i] not in ans`?

LeetCode 349 requires unique result values.

For example, after the first `2` is added:

```python
ans = [2]
```

When another `2` is found, `nums1[i] not in ans` is false, so it is not appended again. Without this check, the result could incorrectly become `[2, 2]`.

## Dry run — Example 1

Input:

```python
nums1 = [1, 2, 2, 1]
nums2 = [2, 2]
```

Initial state:

```python
ans = []
vis = [0, 0]
```

| `nums1[i]` | Match in `nums2` | Already in `ans`? | Action | `ans` |
|---:|---|---|---|---|
| 1 | No | — | Skip | `[]` |
| 2 (first) | `nums2[0]` | No | Add 2; mark `vis[0] = 1` | `[2]` |
| 2 (second) | Another 2 exists | Yes | Skip | `[2]` |
| 1 | No | — | Skip | `[2]` |

Output:

```python
[2]
```

## Dry run — Example 2

Input:

```python
nums1 = [4, 9, 5]
nums2 = [9, 4, 9, 8, 4]
```

- `nums1[0] = 4`: finds `nums2[1] = 4`; append 4 and mark position 1 visited.
- `nums1[1] = 9`: finds `nums2[0] = 9`; append 9 and mark position 0 visited.
- `nums1[2] = 5`: no match.

One valid output:

```python
[4, 9]
```

The order does not matter for LeetCode 349.

## Important Python concepts

| Code | Meaning |
|---|---|
| `len(nums2)` | Number of elements in `nums2` |
| `[0] * len(nums2)` | Creates a zero-filled list of the same length |
| `range(len(nums1))` | Generates indices from 0 to `len(nums1) - 1` |
| `vis[j] == 0` | Checks whether position `j` is unused |
| `vis[j] = 1` | Marks position `j` as used |
| `nums1[i] not in ans` | Checks whether the value is absent from `ans` |
| `ans.append(nums1[i])` | Adds the value to the answer |
| `break` | Stops the inner loop after handling a match |

## Common mistakes

1. Without `nums1[i] not in ans`, a value could be added more than once.
2. Remember to set `vis[j] = 1` after using a matched position.
3. `break` stops the inner loop after the current value is handled.
4. Do not use `if nums2[j] > nums1[i]: break` here: the arrays are not guaranteed to be sorted.

## Complexity analysis

Let `n = len(nums1)`, `m = len(nums2)`, and `k` be the number of unique common values.

- **Time:** O(n × m + n × k) worst case. The nested loops make up to O(n × m) comparisons, and `value not in ans` can take O(k).
- **Space:** O(m + k): O(m) for `vis` and O(k) for the answer.

## LeetCode 349 vs LeetCode 350

| LeetCode 349 — Intersection of Two Arrays | LeetCode 350 — Intersection of Two Arrays II |
|---|---|
| Result values must be unique | Duplicates are allowed |
| Example output: `[2]` | Example output: `[2, 2]` |
| Use a uniqueness check in this approach | Do not use the uniqueness check |

## Quick revision

1. Traverse `nums1` using `i`.
2. Search `nums2` using `j`.
3. Check whether the values are equal.
4. Check `vis[j] == 0`.
5. Check `nums1[i] not in ans`.
6. Append, mark visited, and `break`.

**Key idea:** `vis` prevents reusing the same position in `nums2`; `nums1[i] not in ans` ensures the answer contains unique values.
