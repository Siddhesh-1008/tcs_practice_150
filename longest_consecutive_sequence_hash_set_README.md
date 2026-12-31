# Longest Consecutive Sequence — Hash Set Approach

## Problem
Given an unsorted integer array `nums`, return the length of the longest sequence of consecutive values. Consecutive values do not need to be adjacent in the original array.

Example:
```python
nums = [100, 4, 200, 1, 3, 2]
# Sequence: 1, 2, 3, 4
# Output: 4
```

## Approach
Use a set to store unique numbers and check membership in average O(1) time.

The key condition is:
```python
if num - 1 not in st:
```
If the previous number is absent, `num` is the start of a consecutive sequence. Otherwise, skip it as a starting point because that sequence began earlier.

## Python code with comments

```python
class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:

        # Get the number of elements.
        n = len(nums)

        # If the array is empty, no sequence exists.
        if n == 0:
            return 0

        # Store the longest sequence length found so far.
        longest = 1

        # A set stores only unique numbers and supports
        # average O(1) membership checks.
        st = set()

        # Insert every number from the array into the set.
        for i in range(n):
            st.add(nums[i])

        # Example set: {100, 4, 200, 1, 3, 2}

        # Traverse each unique number.
        for num in st:

            # Start counting only if the previous number
            # is missing. This means num starts a sequence.
            if num - 1 not in st:

                # Start a new sequence with length 1.
                cnt = 1

                # x tracks the current number in this sequence.
                x = num

                # Continue while the next consecutive number exists.
                while x + 1 in st:

                    # Move to the next consecutive number.
                    x = x + 1

                    # Increase the current sequence length.
                    cnt = cnt + 1

                # Keep the maximum sequence length found so far.
                longest = max(longest, cnt)

        # Return the longest consecutive sequence length.
        return longest
```

## Dry run — Example 1

Input:
```python
nums = [100, 4, 200, 1, 3, 2]
```

After building the set:
```python
st = {100, 4, 200, 1, 3, 2}
```

### Find starting numbers

| `num` | Is `num - 1` in set? | Starts a sequence? |
|---:|---|---|
| 1 | No: 0 is missing | Yes |
| 2 | Yes: 1 exists | No |
| 3 | Yes: 2 exists | No |
| 4 | Yes: 3 exists | No |
| 100 | No: 99 is missing | Yes |
| 200 | No: 199 is missing | Yes |

### Sequence starting at 1

Initially:
```python
x = 1
cnt = 1
```

| Check | Exists? | New `x` | `cnt` |
|---|---|---:|---:|
| 2 in set? | Yes | 2 | 2 |
| 3 in set? | Yes | 3 | 3 |
| 4 in set? | Yes | 4 | 4 |
| 5 in set? | No | 4 | 4 |

Sequence: `1 -> 2 -> 3 -> 4`

```python
longest = max(1, 4)  # 4
```

### Sequence starting at 100
`99` is missing, so 100 starts a sequence. `101` is missing, so its length is 1.

```python
longest = max(4, 1)  # 4
```

### Sequence starting at 200
`199` is missing, so 200 starts a sequence. `201` is missing, so its length is 1.

```python
longest = max(4, 1)  # 4
```

Output:
```python
4
```

## Why check `num - 1`?

For:
```python
nums = [1, 2, 3, 4]
st = {1, 2, 3, 4}
```

- `1`: 0 is missing, so start counting.
- `2`: 1 exists, so skip as a starting point.
- `3`: 2 exists, so skip.
- `4`: 3 exists, so skip.

Only `1` starts the sequence. This prevents recounting the same sequence from every element.

## Complexity

Let `n` be the number of elements.

| Operation | Average time |
|---|---:|
| Build the set | O(n) |
| Traverse the set and find starts | O(n) |
| Expand sequences from their starts | O(n) total |
| **Total time** | **O(n) average** |
| **Extra space** | **O(n)** |

Set insertion and membership checks are O(1) on average.

## Sorting vs Hash Set

| Approach | Time | Extra space |
|---|---:|---:|
| Sorting | O(n log n) | Depends on sorting implementation |
| Hash Set | **O(n) average** | O(n) |

## Common mistakes
1. Starting from every number repeats work. Start only when `num - 1` is absent.
2. A set removes duplicate values automatically.
3. Handle an empty array before initializing `longest = 1`.
4. Consecutive values do not need to be adjacent in the original array.

## Quick revision
1. Return `0` if the array is empty.
2. Insert all numbers into a set.
3. Traverse each unique number.
4. If `num - 1` is absent, it is a sequence start.
5. Keep checking `x + 1` and increase `cnt`.
6. Update `longest = max(longest, cnt)`.
7. Return `longest`.

**Core pattern:** Hash Set → Find sequence starts → Expand forward → Track maximum length.
