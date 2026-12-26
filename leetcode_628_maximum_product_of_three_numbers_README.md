# LeetCode 628 — Maximum Product of Three Numbers

## Problem

Given an integer array `nums`, choose exactly three numbers whose product is maximum, and return that maximum product.

### Example 1

**Input**
```python
nums = [-10, -10, 1, 2, 3]
```

**Output**
```python
300
```

**Explanation**

The two smallest numbers are `-10` and `-10`. Their product is positive:

`-10 × -10 × 3 = 300`

### Example 2

**Input**
```python
nums = [1, 2, 3, 4]
```

**Output**
```python
24
```

**Explanation**

The three largest numbers give the maximum product:

`4 × 3 × 2 = 24`

---

## Approach: Sorting

Sort the array in ascending order. After sorting, there are two possible combinations that can produce the maximum product:

1. The three largest numbers: `nums[-1] * nums[-2] * nums[-3]`
2. The two smallest numbers and the largest number: `nums[0] * nums[1] * nums[-1]`

Why check the second case? Because multiplying two negative numbers gives a positive result. For example, `-10 × -10 = 100`; multiplying that by the largest number `3` gives `300`.

## Python Code (with comments)

```python
class Solution:
    def maximumProduct(self, nums):

        # Step 1: Sort the array in ascending order
        nums.sort()

        # CASE 1: Multiply the three largest numbers
        # These are present at the last three positions
        product1 = nums[-1] * nums[-2] * nums[-3]

        # CASE 2: Multiply the two smallest numbers
        # Two negative numbers ka product positive hota hai.
        # Isliye smallest two numbers and largest number multiply karenge.
        product2 = nums[0] * nums[1] * nums[-1]

        # Step 3: Return the maximum product from both cases
        return max(product1, product2)
```

---

## Dry Run — Example 1

**Input**
```python
nums = [-10, -10, 1, 2, 3]
```

### Step 1: Sort the array

```text
[-10, -10, 1, 2, 3]
```

### Step 2: Calculate `product1`

Take the three largest numbers:

```text
product1 = nums[-1] * nums[-2] * nums[-3]
         = 3 * 2 * 1
         = 6
```

### Step 3: Calculate `product2`

Take the two smallest numbers and the largest number:

```text
product2 = nums[0] * nums[1] * nums[-1]
         = -10 * -10 * 3
         = 300
```

### Step 4: Return the larger product

```text
max(6, 300) = 300
```

**Output:** `300`

## Dry Run — Example 2

**Input**
```python
nums = [1, 2, 3, 4]
```

After sorting:

```text
[1, 2, 3, 4]
```

| Expression | Calculation | Result |
|---|---:|---:|
| `product1` | `4 * 3 * 2` | `24` |
| `product2` | `1 * 2 * 4` | `8` |

`max(24, 8) = 24`

**Output:** `24`

---

## Important Python Concepts

### 1. `nums.sort()`

Sorts the original list in ascending order.

Example:
```python
nums = [3, 1, 2]
nums.sort()
print(nums)  # [1, 2, 3]
```

### 2. Negative indexing

Python allows accessing list elements from the end:

| Index | Meaning |
|---|---|
| `nums[-1]` | Last / largest element after sorting |
| `nums[-2]` | Second-largest element |
| `nums[-3]` | Third-largest element |
| `nums[0]` | First / smallest element |
| `nums[1]` | Second-smallest element |

### 3. `max()`

Returns the largest value among the supplied values.

```python
max(6, 300)  # 300
```

---

## Complexity Analysis

Let `n` be the number of elements in `nums`.

| Complexity | Analysis |
|---|---|
| Time | `O(n log n)` — sorting the array |
| Extra space | Depends on the sorting implementation; Python's sort uses auxiliary memory |

The two product calculations and the final `max()` operation take `O(1)` time.

---

## Quick Revision

- Sort the array first.
- Check the product of the three largest numbers.
- Also check the product of the two smallest numbers and the largest number.
- Two negative numbers can produce a positive product.
- Return the larger of the two products using `max()`.

**Key formula:**

```python
max(
    nums[-1] * nums[-2] * nums[-3],
    nums[0] * nums[1] * nums[-1]
)
```
