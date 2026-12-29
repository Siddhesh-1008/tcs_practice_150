# 760. Find All Repeating Elements in an Array

## 1. Problem in simple words

You are given an array `nums`.

Return all elements that appear **more than once** in the array.

Important:
- An element is repeating when its frequency is greater than `1`.
- Add each repeating number to the answer only once.
- The output order does not matter.

## 2. Example

```python
nums = [5, 5, 7, 8, 8, 9]
```

Frequency of each number:

| Number | Frequency | Repeating? |
|---:|---:|---|
| 5 | 2 | Yes |
| 7 | 1 | No |
| 8 | 2 | Yes |
| 9 | 1 | No |

Output:

```python
[5, 8]
```

## 3. Approach — Hash Map / Dictionary

We use a Python dictionary to count how many times each number appears.

- Dictionary key = number.
- Dictionary value = frequency of that number.
- After counting, select numbers whose frequency is greater than `1`.

## 4. Python solution with comments

```python
class Solution:
    def findRepeatingElements(self, nums):

        # Step 1: Create an empty dictionary.
        # Key = number; Value = how many times it appears.
        freq = {}

        # Step 2: Traverse the array and count every number.
        for num in nums:

            # If the number is already present,
            # increase its frequency by 1.
            if num in freq:
                freq[num] = freq[num] + 1

            # If the number is not present,
            # add it with an initial frequency of 1.
            else:
                freq[num] = 1

        # Step 3: Create a list to store repeating numbers.
        ans = []

        # Step 4: Visit each number and its frequency.
        for num, count in freq.items():

            # Frequency greater than 1 means the number repeats.
            if count > 1:

                # Add the number once to the answer list.
                ans.append(num)

        # Step 5: Return all repeating elements.
        return ans


# Example: create the Solution object.
sol = Solution()

# 5 appears twice, 7 once, 8 twice, and 9 once.
print(sol.findRepeatingElements([5, 5, 7, 8, 8, 9]))

# Output: [5, 8]
```

## 5. Dry run

Input:

```python
nums = [5, 5, 7, 8, 8, 9]
```

### First loop — build the frequency dictionary

| Current number | Dictionary after processing |
|---:|---|
| 5 | `{5: 1}` |
| 5 | `{5: 2}` |
| 7 | `{5: 2, 7: 1}` |
| 8 | `{5: 2, 7: 1, 8: 1}` |
| 8 | `{5: 2, 7: 1, 8: 2}` |
| 9 | `{5: 2, 7: 1, 8: 2, 9: 1}` |

Final dictionary:

```python
{
    5: 2,
    7: 1,
    8: 2,
    9: 1
}
```

### Second loop — select repeating numbers

| `num` | `count` | Is `count > 1`? | Action |
|---:|---:|---|---|
| 5 | 2 | True | Add 5 |
| 7 | 1 | False | Ignore |
| 8 | 2 | True | Add 8 |
| 9 | 1 | False | Ignore |

Final answer:

```python
[5, 8]
```

## 6. Another example

Input:

```python
nums = [1, 2, 3, 4]
```

Every number appears once, so no number is repeating.

Output:

```python
[]
```

## 7. Difference between non-repeating and repeating

| Problem | Condition | Example output |
|---|---|---|
| Find all non-repeating elements | `count == 1` | `[7, 9]` |
| Find all repeating elements | `count > 1` | `[5, 8]` |

Both problems use the same frequency-counting dictionary. Only the condition changes.

## 8. Shorter frequency-counting syntax

Instead of writing:

```python
if num in freq:
    freq[num] = freq[num] + 1
else:
    freq[num] = 1
```

You can write:

```python
freq[num] = freq.get(num, 0) + 1
```

Meaning:
- If `num` exists, get its current count.
- If it does not exist, use `0`.
- Add `1` and save the updated count.

## 9. Complexity analysis

Let `n` be the number of elements and `u` be the number of distinct values.

| Complexity | Value | Reason |
|---|---|---|
| Time | `O(n)` average | One pass to count frequencies and one pass over distinct keys |
| Extra space | `O(u)` | Dictionary stores each distinct number |
| Output space | Up to `O(u)` | Answer can contain all distinct numbers |

## 10. Quick revision

1. Create an empty dictionary `freq`.
2. Traverse `nums` and count each number.
3. Create an empty answer list `ans`.
4. Traverse `freq.items()`.
5. If `count > 1`, append the number to `ans`.
6. Return `ans`.

**Memory trick:** `count == 1` means non-repeating; `count > 1` means repeating.
