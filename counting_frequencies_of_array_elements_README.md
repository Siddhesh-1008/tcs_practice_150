# Counting Frequencies of Array Elements

## Problem
Given an array `nums`, count each unique element and return pairs `[element, frequency]`. Each element must appear once in the output.

## Example
**Input**
```python
nums = [1, 2, 2, 1, 3]
```
**Output**
```python
[[1, 2], [2, 2], [3, 1]]
```

## Python Code with Comments and Example

```python
class Solution:
    def countFrequencies(self, nums):

        # Example:
        # nums = [1, 2, 2, 1, 3]

        # STEP 1: Create an empty dictionary.
        # Key = number, Value = frequency/count of that number.
        # Initially: freq = {}
        freq = {}

        # STEP 2: Visit every number in the input array.
        for num in nums:

            # If this number is already a key in the dictionary,
            # it means we have seen it before.
            if num in freq:

                # Increase its existing frequency by 1.
                # Example: second 2 changes freq[2] from 1 to 2.
                freq[num] += 1

            # If the number is not present in the dictionary,
            # this is its first occurrence.
            else:

                # Add it with an initial frequency of 1.
                # Example: first 1 creates the pair 1: 1.
                freq[num] = 1

        # After counting [1, 2, 2, 1, 3]:
        # freq = {1: 2, 2: 2, 3: 1}

        # STEP 3: Create a list to store the final pairs.
        ans = []

        # STEP 4: Read every key-value pair from the dictionary.
        # key is the unique number; value is its frequency.
        for key, value in freq.items():

            # Append [number, frequency] to the answer.
            # Example: key = 1 and value = 2 -> [1, 2].
            ans.append([key, value])

        # STEP 5: Return the list of frequency pairs.
        return ans
```

## Dry Run

Input:
```python
nums = [1, 2, 2, 1, 3]
```

### Count frequencies

| Current `num` | Operation | Dictionary after operation |
|---:|---|---|
| 1 | First occurrence: set count to 1 | `{1: 1}` |
| 2 | First occurrence: set count to 1 | `{1: 1, 2: 1}` |
| 2 | Already exists: increment count | `{1: 1, 2: 2}` |
| 1 | Already exists: increment count | `{1: 2, 2: 2}` |
| 3 | First occurrence: set count to 1 | `{1: 2, 2: 2, 3: 1}` |

### Build the answer

| `key` | `value` | Pair appended |
|---:|---:|---|
| 1 | 2 | `[1, 2]` |
| 2 | 2 | `[2, 2]` |
| 3 | 1 | `[3, 1]` |

Final output:
```python
[[1, 2], [2, 2], [3, 1]]
```

## Example 2

Input:
```python
nums = [7]
```

The number `7` appears once.

Output:
```python
[[7, 1]]
```

## Important Python Concepts

### Dictionary
A dictionary stores key-value pairs:
```python
freq = {1: 2, 2: 2, 3: 1}
```
Here, `1`, `2`, and `3` are keys; their values are their frequencies.

### `num in freq`
Checks whether `num` already exists as a dictionary key.

### `freq.items()`
Returns key-value pairs so they can be unpacked:
```python
for key, value in freq.items():
    ans.append([key, value])
```

## Complexity Analysis

Let `n` be the number of input elements and `u` the number of unique elements.

| Complexity | Value | Explanation |
|---|---|---|
| Time | `O(n)` average | Count all elements, then visit the unique keys |
| Auxiliary space | `O(u)` | Dictionary stores one entry per unique element |
| Output space | `O(u)` | One pair is returned per unique element |

Since `u` can be as large as `n`, auxiliary space is `O(n)` in the worst case.

## Quick Revision

1. Create an empty dictionary: `freq = {}`.
2. Traverse every number in `nums`.
3. If it is already in the dictionary, increment its count.
4. Otherwise, add it with count `1`.
5. Traverse `freq.items()`.
6. Append `[key, value]` to `ans`.
7. Return `ans`.

**Key idea:** Dictionary key = unique element; dictionary value = its frequency.
