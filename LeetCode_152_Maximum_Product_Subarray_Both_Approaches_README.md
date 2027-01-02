# LeetCode 152 – Maximum Product Subarray
## Brute Force and Prefix-Suffix Approaches

## Problem
Given an integer array `nums`, find the maximum product of a contiguous, non-empty subarray and return that product.

## Examples

| Input | Output | Maximum-product subarray |
|---|---:|---|
| `[4, 5, 3, 7, 1, 2]` | `840` | `[4, 5, 3, 7, 1, 2]` |
| `[-5, 0, -2]` | `0` | `[0]` |
| `[1, -2, 3, 4, -4, -3]` | `144` | `[3, 4, -4, -3]` |

---

# Approach 1: Brute Force

## Idea
Use two nested loops to generate every contiguous subarray:
- Outer loop `i` selects the starting index.
- Inner loop `j` selects the ending index, starting from `i`.
- `prod` stores the product of the current subarray.
- Update `maxi` whenever a larger product is found.

Reset `prod = 1` for each new starting index.

## Python code with comments and examples

```python
class Solution:
    def maxProduct(self, nums: list[int]) -> int:

        # Example: nums = [4, 5, 3, 7, 1, 2]

        # Store the maximum product found so far.
        # Negative infinity also handles all-negative arrays.
        maxi = float('-inf')

        # Choose the starting index of the subarray.
        for i in range(len(nums)):

            # Start a fresh product for this starting index.
            prod = 1

            # Choose the ending index.
            # Starting j at i includes single-element subarrays.
            for j in range(i, len(nums)):

                # Extend the current subarray by multiplying nums[j].
                prod = prod * nums[j]

                # Update the maximum product.
                maxi = max(maxi, prod)

        return maxi


# Example 1
obj = Solution()
nums = [4, 5, 3, 7, 1, 2]
print(obj.maxProduct(nums))  # Output: 840

# Example 2
nums = [-5, 0, -2]
print(obj.maxProduct(nums))  # Output: 0

# Example 3
nums = [1, -2, 3, 4, -4, -3]
print(obj.maxProduct(nums))  # Output: 144
```

## Dry run – Brute Force

Input: `nums = [4, 5, 3, 7, 1, 2]`

| Starting index `i` | Products generated | Largest for this start |
|---:|---|---:|
| 0 | `4, 20, 60, 420, 420, 840` | 840 |
| 1 | `5, 15, 105, 105, 210` | 210 |
| 2 | `3, 21, 21, 42` | 42 |
| 3 | `7, 7, 14` | 14 |
| 4 | `1, 2` | 2 |
| 5 | `2` | 2 |

Final output: `840`

## Brute Force complexity
- **Time:** `O(n²)` – two nested loops examine all contiguous subarrays.
- **Auxiliary space:** `O(1)` – only a few variables are used.

---

# Approach 2: Prefix and Suffix Product

## Idea
Negative numbers can change the sign of a product, and zero breaks a product.

Scan the array from both directions:
- `pre` calculates products from left to right.
- `suff` calculates products from right to left.
- `ans` stores the maximum product found.

If a running product becomes zero, reset it to `1` before processing the next element.

## Python code with comments and examples

```python
class Solution:
    def maxProduct(self, nums: list[int]) -> int:

        # Example: nums = [4, 5, 3, 7, 1, 2]

        # Product calculated from left to right.
        pre = 1

        # Product calculated from right to left.
        suff = 1

        # Store the maximum product found so far.
        # Negative infinity handles all-negative arrays.
        ans = float('-inf')

        n = len(nums)

        # Process one element from each end in every iteration.
        for i in range(n):

            # If prefix product became zero, start fresh.
            if pre == 0:
                pre = 1

            # If suffix product became zero, start fresh.
            if suff == 0:
                suff = 1

            # Extend prefix product from the left.
            pre = pre * nums[i]

            # Extend suffix product from the right.
            # nums[n - 1 - i] accesses elements in reverse order.
            suff = suff * nums[n - 1 - i]

            # Compare previous answer with both running products.
            ans = max(ans, pre, suff)

        return ans


# Example 1
obj = Solution()
nums = [4, 5, 3, 7, 1, 2]
print(obj.maxProduct(nums))  # Output: 840

# Example 2
nums = [-5, 0, -2]
print(obj.maxProduct(nums))  # Output: 0

# Example 3
nums = [1, -2, 3, 4, -4, -3]
print(obj.maxProduct(nums))  # Output: 144
```

## Dry run – Prefix and Suffix

Input: `nums = [4, 5, 3, 7, 1, 2]`

Initial values: `pre = 1`, `suff = 1`, `ans = -infinity`.

| `i` | `nums[i]` | `nums[n-1-i]` | `pre` | `suff` | `ans` |
|---:|---:|---:|---:|---:|---:|
| 0 | 4 | 2 | 4 | 2 | 4 |
| 1 | 5 | 1 | 20 | 2 | 20 |
| 2 | 3 | 7 | 60 | 14 | 60 |
| 3 | 7 | 3 | 420 | 42 | 420 |
| 4 | 1 | 5 | 420 | 210 | 420 |
| 5 | 2 | 4 | 840 | 840 | 840 |

Output: `840`

## Dry run – Given input

Input: `nums = [1, -2, 3, 4, -4, -3]`

| `i` | Prefix product (`pre`) | Suffix product (`suff`) | `ans` |
|---:|---:|---:|---:|
| 0 | 1 | -3 | 1 |
| 1 | -2 | 12 | 12 |
| 2 | -6 | 48 | 48 |
| 3 | -24 | 144 | 144 |
| 4 | 96 | -288 | 144 |
| 5 | -288 | -288 | 144 |

Output: `144`

Maximum-product subarray: `[3, 4, -4, -3]`

Product: `3 * 4 * (-4) * (-3) = 144`

## Why use both prefix and suffix?
If a segment's total product is negative, removing a negative value from one end may give a positive product. Scanning from both directions considers both possibilities.

## Why reset after zero?
Zero makes the current running product zero. A subarray after that zero can start independently.

```python
if pre == 0:
    pre = 1

if suff == 0:
    suff = 1
```

We reset to `1` because multiplying the next value by `1` leaves it unchanged.

## Prefix-Suffix complexity
- **Time:** `O(n)` – one loop processes each position once from both directions.
- **Auxiliary space:** `O(1)` – only a fixed number of variables are used.

---

# Comparison

| Feature | Brute Force | Prefix and Suffix |
|---|---|---|
| Main idea | Generate every contiguous subarray product | Scan products from both ends |
| Time | `O(n²)` | `O(n)` |
| Auxiliary space | `O(1)` | `O(1)` |
| Use | Straightforward baseline | Efficient solution |
| Handles negatives and zeros | Yes | Yes |

## Common mistakes
1. Initializing the answer to `0`; this fails for all-negative arrays. Use `float('-inf')`.
2. Not resetting `prod` inside the outer loop in brute force.
3. Starting the inner loop at `0` instead of `i`.
4. Forgetting to reset prefix or suffix after it becomes zero.
5. Confusing a subarray (contiguous) with a subsequence (not necessarily contiguous).

## Quick revision

### Brute Force
- Outer loop chooses the start index.
- Inner loop chooses the end index.
- Multiply each new element into `prod`.
- Update `maxi`.
- Time: `O(n²)`, auxiliary space: `O(1)`.

### Prefix and Suffix
- `pre` moves left to right.
- `suff` moves right to left.
- Reset a running product to `1` after it becomes zero.
- Update `ans` with `max(ans, pre, suff)`.
- Time: `O(n)`, auxiliary space: `O(1)`.

**LeetCode:** 152 – Maximum Product Subarray.
