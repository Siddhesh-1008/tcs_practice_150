# TUF45 – Majority Element II (Extended Boyer-Moore Voting Algorithm)

## Problem

Given an integer array `nums`, return all elements that appear **more than n/3 times**, where `n` is the length of the array.

Return the answer in ascending order.

**Important:** There can be at most two majority elements, but two elements are not compulsory. The answer can contain zero, one, or two elements.

## Examples

| Input | Output |
|---|---|
| `[1, 1, 1, 3, 3, 2, 2, 2]` | `[1, 2]` |
| `[1, 2]` | `[1, 2]` |
| `[1, 2, 3, 4, 5]` | `[]` |
| `[1, 1, 1, 2, 3]` | `[1]` |

## Python code with detailed comments and examples

```python
class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:

        # Example:
        # nums = [1, 1, 1, 3, 3, 2, 2, 2]

        # Step 1: Initialize two possible majority candidates.
        el1 = None
        el2 = None

        # Initialize vote counters for both candidates.
        count1 = 0
        count2 = 0

        # Step 2: First traversal - find two possible candidates.
        for num in nums:

            # If the first counter is zero and the current number
            # is different from the second candidate,
            # select the current number as the first candidate.
            if count1 == 0 and num != el2:
                count1 = 1
                el1 = num

            # If the second counter is zero and the current number
            # is different from the first candidate,
            # select the current number as the second candidate.
            elif count2 == 0 and num != el1:
                count2 = 1
                el2 = num

            # If the current number matches the first candidate,
            # increase the first candidate's vote count.
            elif num == el1:
                count1 += 1

            # If the current number matches the second candidate,
            # increase the second candidate's vote count.
            elif num == el2:
                count2 += 1

            # If the current number matches neither candidate,
            # cancel one vote from both candidates.
            else:
                count1 -= 1
                count2 -= 1

        # Step 3: Reset counters to calculate actual frequencies.
        # First-pass counters are vote balances, not actual frequencies.
        count1 = 0
        count2 = 0

        # Step 4: Second traversal - verify both candidates.
        for num in nums:

            # Count actual occurrences of the first candidate.
            if num == el1:
                count1 += 1

            # Count actual occurrences of the second candidate.
            if num == el2:
                count2 += 1

        # Step 5: Calculate the minimum required frequency.
        n = len(nums)

        # The frequency must be strictly greater than n/3.
        mini = (n // 3) + 1

        # Step 6: Store candidates that pass the frequency check.
        ans = []

        # Check whether the first candidate meets the threshold.
        if count1 >= mini:
            ans.append(el1)

        # Check whether the second candidate meets the threshold.
        if count2 >= mini:
            ans.append(el2)

        # Step 7: Sort the answer in ascending order.
        ans.sort()

        # Return the majority elements.
        return ans


# ================ EXAMPLE 1 ================

obj = Solution()

nums = [1, 1, 1, 3, 3, 2, 2, 2]
print(obj.majorityElement(nums))

# Output: [1, 2]


# ================ EXAMPLE 2 ================

nums = [1, 2]
print(obj.majorityElement(nums))

# Output: [1, 2]


# ================ EXAMPLE 3 ================

nums = [1, 2, 3, 4, 5]
print(obj.majorityElement(nums))

# Output: []


# ================ EXAMPLE 4 ================

nums = [1, 1, 1, 2, 3]
print(obj.majorityElement(nums))

# Output: [1]
```

> **Coding platform note:** If the platform provides the function signature, submit only the `Solution` class. The example calls at the bottom are for local testing.

## Dry run – Example 1

Input:

```python
nums = [1, 1, 1, 3, 3, 2, 2, 2]
```

Array length and threshold:

```python
n = 8
mini = (8 // 3) + 1
mini = 3
```

An element must appear at least 3 times to be a majority element.

### Pass 1 – Candidate selection

Initial values:

```python
el1 = None
el2 = None
count1 = 0
count2 = 0
```

| Number | count1 | count2 | el1 | el2 | Action |
|---:|---:|---:|---:|---:|---|
| 1 | 1 | 0 | 1 | None | Select first candidate |
| 1 | 2 | 0 | 1 | None | Increase first vote |
| 1 | 3 | 0 | 1 | None | Increase first vote |
| 3 | 3 | 1 | 1 | 3 | Select second candidate |
| 3 | 3 | 2 | 1 | 3 | Increase second vote |
| 2 | 2 | 1 | 1 | 3 | Decrease both votes |
| 2 | 1 | 0 | 1 | 3 | Decrease both votes |
| 2 | 1 | 1 | 1 | 2 | Select second candidate as 2 |

After the first pass:

```python
el1 = 1
el2 = 2
```

These are possible candidates. Their actual frequencies still need to be checked.

### Pass 2 – Verify actual frequencies

| Number | Matches el1 (1)? | Matches el2 (2)? | count1 | count2 |
|---:|---|---|---:|---:|
| 1 | Yes | No | 1 | 0 |
| 1 | Yes | No | 2 | 0 |
| 1 | Yes | No | 3 | 0 |
| 3 | No | No | 3 | 0 |
| 3 | No | No | 3 | 0 |
| 2 | No | Yes | 3 | 1 |
| 2 | No | Yes | 3 | 2 |
| 2 | No | Yes | 3 | 3 |

Final frequencies:

```python
count1 = 3
count2 = 3
mini = 3
```

Both candidates meet the threshold, so the answer is:

```python
[1, 2]
```

## Dry run – Example 2

Input:

```python
nums = [1, 2]
```

Here `n = 2`:

```python
mini = (2 // 3) + 1
mini = 1
```

Both `1` and `2` occur once. Since `1 >= 1` and `1 >= 1`, both qualify.

Output:

```python
[1, 2]
```

## Why can there be at most two majority elements?

Every majority element must appear more than `n/3` times.

If three different elements each appeared more than `n/3` times, their combined frequency would be greater than:

```text
n/3 + n/3 + n/3 = n
```

But the array contains only `n` elements. This is impossible.

Therefore, there can be **at most two** majority elements, not exactly two.

- Zero majority elements: `[1, 2, 3, 4, 5]` → `[]`
- One majority element: `[1, 1, 1, 2, 3]` → `[1]`
- Two majority elements: `[1, 2]` → `[1, 2]`

## Important concepts

1. `el1` and `el2` store the two possible candidates.
2. `count1` and `count2` are vote balances during the first pass, not actual frequencies.
3. If the current number matches neither candidate, one vote is cancelled from both candidates.
4. The second pass counts actual occurrences of each candidate separately.
5. `mini = (n // 3) + 1` enforces the strict “more than n/3” condition.
6. `ans.sort()` returns the qualifying elements in ascending order.

## Common mistakes

1. Assuming two majority elements must always exist. There can be zero, one, or two.
2. Using `n // 2 + 1`. That is the threshold for Majority Element I, not Majority Element II.
3. Incrementing both counters when a number matches either candidate. Each counter must count only its own candidate.
4. Skipping the second pass. Candidates must be verified.
5. Treating first-pass vote balances as actual frequencies.

## Complexity analysis

Let `n` be the length of `nums`.

- **Time complexity:** `O(n)` – one pass selects candidates and another verifies their frequencies. Sorting at most two answers takes constant time.
- **Auxiliary space complexity:** `O(1)` – only two candidates, two counters, and an answer list of at most two elements are maintained.

## Quick revision

- Algorithm: Extended Boyer-Moore Voting Algorithm.
- First pass: Find up to two possible candidates.
- Second pass: Verify their actual frequencies.
- Threshold: `(n // 3) + 1`.
- Return candidates whose frequency is at least the threshold.
- Maximum possible majority elements: 2.
- Time: `O(n)`.
- Auxiliary space: `O(1)`.
