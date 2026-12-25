# Sort an Array of 0's, 1's and 2's — Counting Method

## Problem
Given an array `nums` containing only `0`, `1`, and `2`, sort it in non-decreasing order in-place.

### Example
Input:
```python
nums = [1, 0, 2, 1, 0]
```
Output:
```python
[0, 0, 1, 1, 2]
```

## Approach: Counting Method
Count the occurrences of each value using three counters:
- `cnt0`: number of zeroes
- `cnt1`: number of ones
- `cnt2`: number of twos

Then overwrite the original array: first zeroes, then ones, then twos. No extra array is created.

## Fully Commented Python Code
```python
class Solution:
    def sortColors(self, nums):

        # Initialize three counters to count 0s, 1s and 2s
        cnt0 = 0
        cnt1 = 0
        cnt2 = 0

        # STEP 1: Traverse the complete array to count occurrences
        for i in range(len(nums)):

            # If the current element is 0, increase cnt0
            if nums[i] == 0:
                cnt0 += 1

            # If the current element is 1, increase cnt1
            elif nums[i] == 1:
                cnt1 += 1

            # Otherwise, the element must be 2, so increase cnt2
            else:
                cnt2 += 1

        # STEP 2: Place all 0s at the beginning
        # range(cnt0) gives indices from 0 to cnt0-1
        for i in range(cnt0):
            nums[i] = 0

        # STEP 3: Place all 1s immediately after the 0s
        # Start at cnt0 and stop before cnt0 + cnt1
        for i in range(cnt0, cnt0 + cnt1):
            nums[i] = 1

        # STEP 4: Place all 2s after the 1s
        # Start after all 0s and 1s, and continue to the end
        for i in range(cnt0 + cnt1, len(nums)):
            nums[i] = 2

        # Return the sorted array
        return nums
```

## Dry Run

Input:
```python
nums = [1, 0, 2, 1, 0]
```

### Step 1: Count the values

| Index | Value | Counter updated | `(cnt0, cnt1, cnt2)` |
|---:|---:|---|---|
| 0 | 1 | `cnt1 += 1` | (0, 1, 0) |
| 1 | 0 | `cnt0 += 1` | (1, 1, 0) |
| 2 | 2 | `cnt2 += 1` | (1, 1, 1) |
| 3 | 1 | `cnt1 += 1` | (1, 2, 1) |
| 4 | 0 | `cnt0 += 1` | (2, 2, 1) |

Final counts:
```python
cnt0 = 2
cnt1 = 2
cnt2 = 1
```

### Step 2: Fill zeroes
```python
for i in range(cnt0):
    nums[i] = 0
```
`range(2)` gives indices `0` and `1`.

Array: `[0, 0, 2, 1, 0]`

### Step 3: Fill ones
```python
for i in range(cnt0, cnt0 + cnt1):
    nums[i] = 1
```
`range(2, 4)` gives indices `2` and `3`.

Array: `[0, 0, 1, 1, 0]`

### Step 4: Fill twos
```python
for i in range(cnt0 + cnt1, len(nums)):
    nums[i] = 2
```
`range(4, 5)` gives index `4`.

Final array:
```python
[0, 0, 1, 1, 2]
```

## Understanding the Ranges

For `cnt0 = 2`, `cnt1 = 2`, and `len(nums) = 5`:

| Loop | Range | Indices changed | Value written |
|---|---|---|---|
| Zeroes | `range(0, 2)` | 0, 1 | 0 |
| Ones | `range(2, 4)` | 2, 3 | 1 |
| Twos | `range(4, 5)` | 4 | 2 |

Python's `range(start, stop)` includes `start` but excludes `stop`.

## Important Points
- The input contains only `0`, `1`, and `2`, so the final `else` counts a `2`.
- Count all values before overwriting the array.
- `cnt0` tells us where the ones should start.
- `cnt0 + cnt1` tells us where the twos should start.
- `cnt2` is counted but does not need to be used in the final loop; all remaining positions are filled with `2`.
- The original array is modified in-place.

## Complexity Analysis

Let `n` be the length of the array.

| Complexity | Value | Explanation |
|---|---|---|
| Time | `O(n)` | One counting pass and writing loops that together visit `n` positions. |
| Auxiliary Space | `O(1)` | Only three counters and loop variables are used. |

## Common Approaches

| Approach | Technique | Time | Auxiliary Space |
|---|---|---:|---:|
| Brute force | Comparison-based sorting | `O(n log n)` | Depends on sorting implementation |
| Better | Counting method | `O(n)` | `O(1)` |
| Optimal | Dutch National Flag Algorithm | `O(n)` | `O(1)` |

The Dutch National Flag Algorithm sorts in one traversal using three pointers.

## Quick Revision
```text
1. Initialize cnt0, cnt1 and cnt2 to 0.
2. Traverse nums and count 0s, 1s and 2s.
3. Fill the first cnt0 positions with 0.
4. Fill the next cnt1 positions with 1.
5. Fill all remaining positions with 2.
6. Return the modified array if the platform expects a return value.
```

**Pattern:** Counting  
**Technique:** In-place overwrite  
**Problem:** Sort an Array of 0's, 1's and 2's
