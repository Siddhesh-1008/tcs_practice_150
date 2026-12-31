# Majority Element — Boyer-Moore Voting Algorithm

## Problem
Given an integer array `nums` of size `n`, return the element that appears more than `n / 2` times. A majority element appears strictly more than half the array length.

## Approach
Boyer-Moore uses cancellation:
- Keep a candidate `el` and vote balance `count`.
- If `count` is zero, select the current number as the new candidate.
- If the current number equals the candidate, increment `count`.
- Otherwise, decrement `count`.
- Verify the candidate's actual frequency in a second traversal.

**Important:** `count` is the remaining vote balance after cancellations, not the candidate's actual frequency.

## Python code with comments

```python
class Solution:
    def majorityElement(self, nums: list[int]) -> int:

        # Store the remaining vote balance for the candidate.
        count = 0
        el = None

        # First traversal: find a possible majority candidate.
        for i in range(len(nums)):

            # If no votes remain, choose the current number
            # as the new candidate and give it one vote.
            if count == 0:
                count = 1
                el = nums[i]

            # If the current number matches the candidate,
            # increase the candidate's vote balance.
            elif nums[i] == el:
                count = count + 1

            # A different number cancels one candidate vote.
            else:
                count = count - 1

        # Second traversal: verify the candidate's actual frequency.
        count1 = 0

        for num in nums:
            if num == el:
                count1 = count1 + 1

        # A majority element must appear strictly more than n // 2 times.
        if count1 > len(nums) // 2:
            return el

        # Return -1 if there is no majority element.
        return -1
```

## Dry run — Example 1

Input:
```python
nums = [7, 0, 0, 1, 7, 7, 2, 7, 7]
```

Initially:
```python
count = 0
el = None
```

### First traversal — Candidate selection

| Index | Number | Action | `count` | `el` |
|---:|---:|---|---:|---:|
| 0 | 7 | Count is 0; choose 7 | 1 | 7 |
| 1 | 0 | Different; decrement | 0 | 7 |
| 2 | 0 | Count is 0; choose 0 | 1 | 0 |
| 3 | 1 | Different; decrement | 0 | 0 |
| 4 | 7 | Count is 0; choose 7 | 1 | 7 |
| 5 | 7 | Same; increment | 2 | 7 |
| 6 | 2 | Different; decrement | 1 | 7 |
| 7 | 7 | Same; increment | 2 | 7 |
| 8 | 7 | Same; increment | 3 | 7 |

After the first traversal:
```python
el = 7
count = 3
```

`count = 3` is the remaining vote balance after cancellations. It does not mean 7 appears only three times.

### Second traversal — Verification

Count the actual occurrences of candidate `7`:

| Number visited | Equals 7? | `count1` |
|---:|---|---:|
| 7 | Yes | 1 |
| 0 | No | 1 |
| 0 | No | 1 |
| 1 | No | 1 |
| 7 | Yes | 2 |
| 7 | Yes | 3 |
| 2 | No | 3 |
| 7 | Yes | 4 |
| 7 | Yes | 5 |

```python
count1 = 5
len(nums) // 2 = 4

5 > 4  # True
```

Output:
```python
7
```

## Dry run — Example 2

Input:
```python
nums = [1, 1, 1, 2, 1, 2]
```

| Index | Number | Action | `count` | `el` |
|---:|---:|---|---:|---:|
| 0 | 1 | Choose candidate 1 | 1 | 1 |
| 1 | 1 | Same; increment | 2 | 1 |
| 2 | 1 | Same; increment | 3 | 1 |
| 3 | 2 | Different; decrement | 2 | 1 |
| 4 | 1 | Same; increment | 3 | 1 |
| 5 | 2 | Different; decrement | 2 | 1 |

Candidate is `1`. Verification finds it 4 times:

```python
4 > len(nums) // 2
4 > 3  # True
```

Output:
```python
1
```

## Cancellation intuition

Example:
```python
nums = [7, 0, 0, 7, 7]
```

- First `7`: choose 7; count becomes 1.
- `0`: different; cancel one vote; count becomes 0.
- Next `0`: count is zero, so choose 0; count becomes 1.
- `7`: different; cancel one vote; count becomes 0.
- Last `7`: choose 7; count becomes 1.

The final candidate is 7. Its actual frequency is 3, which is greater than `5 // 2 = 2`.

A majority element occurs more than all other elements combined, so cancelling it against different elements cannot eliminate all its occurrences.

## Complexity

Let `n` be the length of the array.

| Operation | Time |
|---|---:|
| First traversal | O(n) |
| Verification traversal | O(n) |
| **Total time** | **O(n)** |
| **Extra space** | **O(1)** |

## Common mistakes

1. `count` is not the actual frequency; it is the remaining vote balance.
2. Verify the candidate in a second pass when a majority is not guaranteed.
3. Use `count1 > len(nums) // 2`, not `>=`.
4. Select a new candidate only when `count == 0`.

## Comparison

| Approach | Time | Extra space |
|---|---:|---:|
| Brute force frequency counting | O(n²) | O(1) |
| Hash Map / Dictionary | O(n) average | O(n) |
| Boyer-Moore Voting | **O(n)** | **O(1)** |

## Quick revision

- `count == 0` → choose a new candidate.
- Same number as candidate → increment count.
- Different number → decrement count.
- Second pass → count actual candidate frequency.
- If frequency is greater than `n // 2`, return candidate.

**Core pattern:** Candidate selection by cancellation → Frequency verification.
