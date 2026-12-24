# Leaders in an Array — Optimal Right-to-Left Approach

## Problem
A leader is an element strictly greater than every element to its right. The rightmost element is always a leader. Return leaders in their original left-to-right order.

Example:
```python
arr = [16, 17, 4, 3, 5, 2]
# Output: [17, 5, 2]
```

## Approach
Traverse from right to left while maintaining `maxi`, the maximum element seen so far on the right.

1. Create `ans = []`.
2. Set `maxi = float('-inf')`.
3. Traverse indexes from `n-1` down to `0`.
4. If `arr[i] > maxi`, append `arr[i]` to `ans`.
5. Update `maxi = max(maxi, arr[i])`.
6. Reverse `ans` to restore original order.

## Python Code with Detailed Comments

```python
# Function to find the leaders in an array
def leaders(arr):

    # Example:
    # arr = [16, 17, 4, 3, 5, 2]

    # Step 1: Find the length of the array.
    n = len(arr)  # n = 6

    # Step 2: Create an empty list to store leaders.
    ans = []

    # Step 3: Initialize maximum with negative infinity.
    # This stores the maximum element seen so far on the right.
    maxi = float('-inf')

    # Step 4: Traverse the array from right to left.
    # range(5, -1, -1) gives 5, 4, 3, 2, 1, 0.
    for i in range(n - 1, -1, -1):

        # Step 5: Check if current element is greater than maxi.
        if arr[i] > maxi:

            # If yes, current element is a leader.
            # 2 > -inf, so add 2.
            # Then 5 > 2, so add 5.
            # 3 is not greater than 5, so ignore it.
            ans.append(arr[i])

        # Step 6: Update maxi with the largest value
        # seen so far from the right.
        maxi = max(maxi, arr[i])

    # Step 7: We traversed from right to left,
    # so leaders are stored in reverse order.
    # [2, 5, 17] becomes [17, 5, 2].
    ans.reverse()

    # Step 8: Return leaders in original array order.
    return ans


# Main program
if __name__ == "__main__":

    # Given input array.
    arr = [16, 17, 4, 3, 5, 2]

    # Call the leaders function.
    result = leaders(arr)

    # Print leaders separated by spaces.
    print(" ".join(map(str, result)))

    # Output: 17 5 2
```

## Detailed Dry Run

Input: `arr = [16, 17, 4, 3, 5, 2]`

Initially: `ans = []`, `maxi = -inf`.

| i | arr[i] | maxi before | Leader? | ans |
|---:|---:|---:|---|---|
| 5 | 2 | -∞ | Yes | `[2]` |
| 4 | 5 | 2 | Yes | `[2, 5]` |
| 3 | 3 | 5 | No | `[2, 5]` |
| 2 | 4 | 5 | No | `[2, 5]` |
| 1 | 17 | 5 | Yes | `[2, 5, 17]` |
| 0 | 16 | 17 | No | `[2, 5, 17]` |

After the loop, `ans = [2, 5, 17]`. Reverse it to get `[17, 5, 2]`.

**Final output:** `[17, 5, 2]`

## Important Lines Explained

### Why `maxi = float('-inf')`?
It ensures the rightmost element is always greater than the initial maximum, including when array values are negative.

### Why `arr[i] > maxi`?
`maxi` is the largest element already seen to the right. If the current value is strictly greater, it is a leader. Use `>` rather than `>=` because the problem says strictly greater.

### Why update `maxi` after checking?
First compare the current value with the maximum on its right. Then update the maximum so it is ready for the next element to the left.

### Why `ans.reverse()`?
Leaders are discovered from right to left, but the required output order is left to right. `reverse()` changes the list in-place and returns `None`, so reverse first and then return `ans`.

## Second Example

```python
arr = [-3, 4, 5, 1, -4, -5]
# Output: [5, 1, -4, -5]
```

## Complexity Analysis

- **Time:** O(n) — one traversal and one reversal.
- **Auxiliary space:** O(1) excluding the output list. The output list can hold up to n leaders, so total space including output is O(n).

## Brute Force vs Optimal

| Approach | Time | Extra space excluding output |
|---|---:|---:|
| Brute force | O(n²) | O(1) |
| Right-to-left with `maxi` | O(n) | O(1) |

## Quick Revision Code

```python
def leaders(arr):
    ans = []
    maxi = float('-inf')

    for i in range(len(arr) - 1, -1, -1):
        if arr[i] > maxi:
            ans.append(arr[i])
        maxi = max(maxi, arr[i])

    ans.reverse()
    return ans
```
