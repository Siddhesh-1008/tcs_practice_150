# Non-Repeating Elements — XOR vs Hash Map

## 1. Meaning of non-repeating

A non-repeating element appears exactly once in the array.

Example:

```python
nums = [5, 5, 7, 8, 8, 9]
```

| Number | Frequency | Include? |
|---:|---:|---|
| 5 | 2 | No |
| 7 | 1 | Yes |
| 8 | 2 | No |
| 9 | 1 | Yes |

Answer: `[7, 9]`

## 2. Case A — Exactly one non-repeating element: XOR

Use simple XOR when:
1. Exactly one element appears once.
2. Every other element appears exactly twice.

Example: `[2, 3, 5, 3, 2]` → answer `5`.

### XOR properties

- `a ^ a = 0`
- `a ^ 0 = a`
- `a ^ b ^ a = b`

Same pairs cancel, leaving the one unpaired value.

### Code with comments

```python
class Solution:
    def singleNonRepeating(self, nums):

        # Start from 0 because x ^ 0 = x.
        ans = 0

        # XOR every number in the array.
        for num in nums:

            # Every number appearing twice cancels itself.
            # The one number appearing once remains.
            ans = ans ^ num

        # Return the single non-repeating number.
        return ans


sol = Solution()
print(sol.singleNonRepeating([2, 3, 5, 3, 2]))

# Output: 5
```

### Dry run

| Step | Number | XOR calculation | ans |
|---:|---:|---|---:|
| Start | — | Initial value | 0 |
| 1 | 2 | `0 ^ 2` | 2 |
| 2 | 3 | `2 ^ 3` | 1 |
| 3 | 5 | `1 ^ 5` | 4 |
| 4 | 3 | `4 ^ 3` | 7 |
| 5 | 2 | `7 ^ 2` | 5 |

The pairs cancel: `2 ^ 2 = 0` and `3 ^ 3 = 0`. The remaining answer is `5`.

Complexity:
- Time: `O(n)`
- Extra space: `O(1)`

## 3. Case B — Find all non-repeating elements: Hash Map

Use a Hash Map (Python dictionary) when you need **all** elements that appear exactly once. There may be multiple such elements.

Example: `[5, 5, 7, 8, 8, 9]` → answer `[7, 9]`.

### Code with comments

```python
class Solution:
    def find_all_non_repeating_elems(self, nums):

        # Step 1: Create an empty dictionary.
        # Key = number; Value = its frequency.
        freq = {}

        # Step 2: Count how many times each number appears.
        for num in nums:

            # If number already exists, increase its count.
            if num in freq:
                freq[num] = freq[num] + 1

            # If it is new, start its count at 1.
            else:
                freq[num] = 1

        # Step 3: Store all numbers appearing exactly once.
        ans = []

        # Step 4: Check each number and its frequency.
        for num, count in freq.items():

            # Frequency 1 means non-repeating.
            if count == 1:
                ans.append(num)

        # Step 5: Return all non-repeating numbers.
        return ans


sol = Solution()
print(sol.find_all_non_repeating_elems([5, 5, 7, 8, 8, 9]))

# Output: [7, 9]
```

### Dry run

After the first loop, dictionary:

```python
{
    5: 2,
    7: 1,
    8: 2,
    9: 1
}
```

| Number | Count | Check `count == 1` | Action |
|---:|---:|---|---|
| 5 | 2 | False | Ignore |
| 7 | 1 | True | Add 7 |
| 8 | 2 | False | Ignore |
| 9 | 1 | True | Add 9 |

Final answer: `[7, 9]`.

Complexity:
- Time: `O(n)` average
- Extra space: `O(u)` for `u` distinct values (plus the output list).

## 4. Why simple XOR does not find all unique elements

Input:

```python
nums = [5, 5, 7, 8, 8, 9]
```

The unique values are `7` and `9`.

XOR of all values:

```text
5 ^ 5 ^ 7 ^ 8 ^ 8 ^ 9
= 0 ^ 7 ^ 0 ^ 9
= 7 ^ 9
= 14
```

XOR returns the combined integer `14`, not the list `[7, 9]`. It cannot separate an arbitrary number of unique values by itself.

**Advanced exception:** If exactly two elements are unique and every other element occurs twice, a special XOR + bit-partition method can find those two values. That is a different problem from finding any number of unique values.

## 5. Quick comparison

| Problem condition | Approach |
|---|---|
| Exactly one element appears once; every other element appears twice | XOR |
| Find all elements appearing exactly once | Hash Map |
| Count frequency of every element | Hash Map |
| Exactly two unique elements; all others appear twice | XOR + bit manipulation |

## 6. Key interview reminders

- Non-repeating means frequency exactly `1`.
- Repeating means frequency greater than `1`.
- Simple XOR is suitable only when there is exactly one unique value and all other values occur in pairs.
- A Hash Map is suitable when you need to identify all values with frequency `1`.
- Short frequency update: `freq[num] = freq.get(num, 0) + 1`

## 7. Practice

1. `[4, 2, 4, 7, 2]` — exactly one unique value; answer `7` using XOR.
2. `[4, 2, 4, 7, 2, 9]` — multiple unique values; answer `[7, 9]` using Hash Map.
3. `[3, 3, 6, 6]` — no unique values; answer `[]` using Hash Map.

**Memory trick:** One unique number + all others in pairs → XOR. Need all unique numbers → Hash Map.
