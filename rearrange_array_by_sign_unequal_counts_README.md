# Rearrange Array Elements by Sign — Unequal Counts

## Problem
Given an array of positive and negative integers, rearrange it so that positive and negative values alternate for as many pairs as possible. Preserve the relative order within each sign group. Place any remaining values from the larger group at the end.

Unlike LeetCode 2149, this variation allows unequal counts.

## Example 1 — More Positive Numbers
Input:
```python
nums = [1, 2, -3, 4, 5, -6, 7]
```
Output:
```python
[1, -3, 2, -6, 4, 5, 7]
```
Positive values: `[1, 2, 4, 5, 7]`  
Negative values: `[-3, -6]`

## Approach
1. Separate values into `pos` and `neg` lists, preserving their order.
2. Alternate as many positive-negative pairs as possible.
3. Append the remaining values from the larger list.

Positive values are placed at even indices (`0, 2, 4, ...`) and negative values at odd indices (`1, 3, 5, ...`).

## Python Code with Comments
```python
class Solution:
    def rearrangeArray(self, nums):

        # Create two separate lists for positive and negative numbers
        pos = []
        neg = []

        # Separate positive and negative elements
        for num in nums:

            # If the number is positive, add it to pos
            if num > 0:
                pos.append(num)

            # Otherwise, add it to neg
            else:
                neg.append(num)

        # Check if positive numbers are more than negative numbers
        if len(pos) > len(neg):

            # Arrange positive and negative numbers alternately
            # Continue until all negative numbers are placed
            for i in range(len(neg)):

                # Place positive number at an even index
                nums[2 * i] = pos[i]

                # Place negative number at the next odd index
                nums[2 * i + 1] = neg[i]

            # Find the next empty index after alternating pairs
            index = len(neg) * 2

            # Place remaining positive numbers at the end
            for i in range(len(neg), len(pos)):

                # Copy the remaining positive number into nums
                nums[index] = pos[i]

                # Move to the next index
                index = index + 1

        # Negative numbers are more or equal
        else:

            # Arrange positive and negative numbers alternately
            # Continue until all positive numbers are placed
            for i in range(len(pos)):

                # Place positive number at an even index
                nums[2 * i] = pos[i]

                # Place negative number at the next odd index
                nums[2 * i + 1] = neg[i]

            # Find the next empty index after alternating pairs
            index = len(pos) * 2

            # Place remaining negative numbers at the end
            for i in range(len(pos), len(neg)):

                # Copy the remaining negative number into nums
                nums[index] = neg[i]

                # Move to the next index
                index = index + 1

        # Return the rearranged array
        return nums
```

## Dry Run 1 — Positive Numbers Are More

Input:
```python
nums = [1, 2, -3, 4, 5, -6, 7]
```

Separate the values:
```python
pos = [1, 2, 4, 5, 7]
neg = [-3, -6]
```

Since `len(pos) = 5` and `len(neg) = 2`, the `if` block executes.

### Alternate the pairs

| `i` | `pos[i]` | `neg[i]` | Positions written |
|---:|---:|---:|---|
| 0 | 1 | -3 | `nums[0]`, `nums[1]` |
| 1 | 2 | -6 | `nums[2]`, `nums[3]` |

After alternating, the first four positions are:
```python
[1, -3, 2, -6, ...]
```

### Append remaining positive values

```python
index = len(neg) * 2  # 4
```

| `i` | `pos[i]` | `index` | Assignment |
|---:|---:|---:|---|
| 2 | 4 | 4 | `nums[4] = 4` |
| 3 | 5 | 5 | `nums[5] = 5` |
| 4 | 7 | 6 | `nums[6] = 7` |

Final output:
```python
[1, -3, 2, -6, 4, 5, 7]
```

## Dry Run 2 — Negative Numbers Are More

Input:
```python
nums = [1, -2, 3, -4, -5, -6]
```

Separate the values:
```python
pos = [1, 3]
neg = [-2, -4, -5, -6]
```

Since `len(pos) = 2` and `len(neg) = 4`, the `else` block executes.

Alternate the pairs:
```python
[1, -2, 3, -4, ...]
```

Find the next index:
```python
index = len(pos) * 2  # 4
```

Place the remaining negatives:
```python
nums[4] = -5
nums[5] = -6
```

Final output:
```python
[1, -2, 3, -4, -5, -6]
```

## Index Formulas

| Purpose | Formula | Positions |
|---|---|---|
| Positive position | `2 * i` | 0, 2, 4, 6, ... |
| Negative position | `2 * i + 1` | 1, 3, 5, 7, ... |
| First position after pairs when negatives are fewer | `2 * len(neg)` | Example: 4 |
| First position after pairs when positives are fewer or equal | `2 * len(pos)` | Example: 4 |

## Important Points
- Separate values before overwriting `nums`.
- `pos` and `neg` preserve the original order within each sign group.
- Alternate as many pairs as possible.
- Append remaining values from the larger group at the end.
- The input array is modified in-place after creating the two temporary lists.
- This implementation assumes there are no zeroes.

## Complexity Analysis

Let `n` be the length of `nums`.

| Complexity | Value | Explanation |
|---|---|---|
| Time | `O(n)` | One pass separates values; another writes them into the result positions. |
| Auxiliary Space | `O(n)` | `pos` and `neg` together store all `n` values. |

## Quick Revision
```text
1. Create pos and neg lists.
2. Traverse nums and separate values by sign.
3. If positives are more:
   - Alternate pairs.
   - Append remaining positives.
4. Otherwise:
   - Alternate pairs.
   - Append remaining negatives.
5. Return nums.
```

**Pattern:** Two groups + index placement  
**Technique:** Alternating placement with leftover elements  
**Variation:** Rearrange Array Elements by Sign — unequal counts
