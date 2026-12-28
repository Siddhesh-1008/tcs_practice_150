# LeetCode 287 — Find the Duplicate Number

## Problem
Given an array `nums` of length `n + 1`, where every value is in `[1, n]`, exactly one number is repeated (possibly more than twice). Return that duplicate.

Requirements:
- Do not modify the original array.
- Use `O(1)` auxiliary space.
- Run in less than `O(n²)` time.

## Example

**Input**
```python
nums = [1, 3, 4, 2, 2]
```

**Output**
```python
2
```

## Approach: Floyd's Cycle Detection (Slow and Fast Pointers)

Treat each array value as the next index to visit. The repeated number creates a cycle in this traversal. Floyd's algorithm first finds a meeting point inside the cycle, then finds the cycle entrance. That entrance is the duplicate number.

## Python code with comments

```python
class Solution:
    def findDuplicate(self, nums):

        # Example: nums = [1, 3, 4, 2, 2]

        # Step 1: Start both pointers at index 0
        slow = 0
        fast = 0

        # Step 2: Detect a meeting point inside the cycle
        while True:

            # Slow pointer moves one step
            slow = nums[slow]

            # Fast pointer moves two steps
            fast = nums[nums[fast]]

            # If both pointers meet, the cycle is detected
            if slow == fast:
                break

        # Step 3: Reset slow to index 0
        slow = 0

        # Step 4: Move both pointers one step at a time
        # Their next meeting point is the cycle entrance
        while slow != fast:
            slow = nums[slow]
            fast = nums[fast]

        # Step 5: The cycle entrance is the duplicate number
        return slow
```

## Dry run — Example 1

Input:
```python
nums = [1, 3, 4, 2, 2]
```

### Phase 1: Detect the cycle

Initially, `slow = 0` and `fast = 0`.

| Iteration | Slow calculation | Fast calculation | Slow | Fast |
|---|---|---|---:|---:|
| Start | — | — | 0 | 0 |
| 1 | `nums[0] = 1` | `nums[nums[0]] = nums[1] = 3` | 1 | 3 |
| 2 | `nums[1] = 3` | `nums[nums[3]] = nums[2] = 4` | 3 | 4 |
| 3 | `nums[3] = 2` | `nums[nums[4]] = nums[2] = 4` | 2 | 4 |
| 4 | `nums[2] = 4` | `nums[nums[4]] = nums[2] = 4` | 4 | 4 |

Both pointers meet at index `4`.

### Phase 2: Reset slow

```python
slow = 0
```

Now `slow = 0`, `fast = 4`.

### Phase 3: Find the cycle entrance

Move both pointers one step at a time:

| Iteration | Slow calculation | Fast calculation | Slow | Fast |
|---|---|---|---:|---:|
| Start | — | — | 0 | 4 |
| 1 | `nums[0] = 1` | `nums[4] = 2` | 1 | 2 |
| 2 | `nums[1] = 3` | `nums[2] = 4` | 3 | 4 |
| 3 | `nums[3] = 2` | `nums[4] = 2` | 2 | 2 |

Both pointers meet at `2`.

**Output:** `2`

## Example 2

**Input**
```python
nums = [3, 1, 3, 4, 2]
```

**Output**
```python
3
```

## Why reset one pointer?

After the first collision inside the cycle, reset `slow` to index `0`. Moving both pointers one step at a time makes them meet at the cycle entrance, which corresponds to the duplicate number.

## Complexity Analysis

| Complexity | Value | Reason |
|---|---|---|
| Time | `O(n)` | Both phases take linear time |
| Auxiliary space | `O(1)` | Only two pointer variables are used |
| Modifies input? | No | The array is only read |

## Quick Revision

1. Initialize `slow = 0` and `fast = 0`.
2. Move slow one step: `slow = nums[slow]`.
3. Move fast two steps: `fast = nums[nums[fast]]`.
4. Continue until they meet.
5. Reset `slow = 0`.
6. Move both one step at a time until they meet again.
7. Return the meeting value: the duplicate number.

**Key idea:** Floyd's algorithm detects a cycle without modifying the array or using an extra data structure.
