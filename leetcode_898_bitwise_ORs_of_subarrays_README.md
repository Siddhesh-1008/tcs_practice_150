# LeetCode 898 — Bitwise ORs of Subarrays

## 1. Problem

Given an integer array `arr`, find the bitwise OR of every non-empty contiguous subarray and return the number of distinct OR results.

Example:

```python
arr = [1, 2, 4]
```

Subarrays: `[1]`, `[2]`, `[4]`, `[1,2]`, `[2,4]`, `[1,2,4]`.

Their OR results are `1, 2, 4, 3, 6, 7`. There are 6 distinct results, so return `6`.

## 2. Bitwise OR (`|`)

| A | B | A \| B |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 1 |

A bit becomes 1 if either input bit is 1.

```text
  1 = 001
  2 = 010
      ---
1|2 = 011 = 3
```

## 3. Brute-force approach

Choose every starting index, then extend the subarray to every ending index.

```python
class Solution:
    def subarrayBitwiseORs(self, arr):
        result = set()

        for i in range(len(arr)):
            ans = 0

            for j in range(i, len(arr)):
                ans = ans | arr[j]
                result.add(ans)

        return len(result)
```

For `[1, 2, 4]`:
- Start at index 0: `[1]`, `[1,2]`, `[1,2,4]` → `1, 3, 7`.
- Start at index 1: `[2]`, `[2,4]` → `2, 6`.
- Start at index 2: `[4]` → `4`.

The set becomes `{1, 2, 3, 4, 6, 7}`.

This approach is `O(n²)` time and can cause TLE for large arrays.

## 4. Optimized approach using sets

We use three sets/variables:

| Name | Meaning |
|---|---|
| `current` | OR results of subarrays ending at the previous index |
| `new_set` | OR results of subarrays ending at the current index |
| `result` | All distinct OR results found in the entire array |

For each new number `num`:
1. Start a new one-element subarray `[num]`, so add `num`.
2. Extend every previous subarray by adding `num` to its end. Its new OR is `value | num`.
3. Save these new results in `current` and add them to the overall `result`.

## 5. Optimized Python code with detailed comments

```python
class Solution:
    def subarrayBitwiseORs(self, arr):

        # OR results of subarrays ending at the previous index.
        # Initially, no elements have been processed.
        current = set()

        # All distinct OR results found in the whole array.
        result = set()

        # Process each number one by one.
        # For [1, 2, 4], num will be 1, then 2, then 4.
        for num in arr:

            # OR results of subarrays ending at this current index.
            new_set = set()

            # Start a new subarray containing only num.
            # Example: when num = 4, subarray [4] has OR result 4.
            new_set.add(num)

            # Extend each subarray that ended at the previous index.
            for value in current:

                # Example: value = 1, num = 2:
                # Previous subarray [1] becomes [1, 2].
                # Its OR is 1 | 2 = 3.
                new_set.add(value | num)

            # These are now all OR results ending at this index.
            current = new_set

            # Save these results globally. A set ignores duplicates.
            result.update(current)

        # Count the distinct OR results.
        return len(result)
```

## 6. Detailed dry run

Input:

```python
arr = [1, 2, 4]
```

### Step 1: `num = 1`

Before processing:

```text
current = {}
result  = {}
```

Create `new_set = {}`.

Start the one-element subarray `[1]`:

```python
new_set.add(1)
```

Now `new_set = {1}`. The inner loop does not run because `current` is empty.

Update:

```python
current = new_set
result.update(current)
```

After step 1:

```text
current = {1}
result  = {1}
```

### Step 2: `num = 2`

Before processing:

```text
current = {1}
result  = {1}
```

Create `new_set = {}`.

Start the new subarray `[2]`:

```python
new_set.add(2)
```

Now `new_set = {2}`.

The inner loop takes `value = 1`:

```python
1 | 2 = 3
```

This extends `[1]` into `[1, 2]`. Add 3:

```text
new_set = {2, 3}
```

Update:

```text
current = {2, 3}
result  = {1, 2, 3}
```

### Step 3: `num = 4`

Before processing:

```text
current = {2, 3}
result  = {1, 2, 3}
```

Create `new_set = {}`.

Start the new subarray `[4]`:

```python
new_set.add(4)
```

Now `new_set = {4}`.

The inner loop processes each value in `current`.

**First: `value = 2`**

```python
2 | 4 = 6
```

This extends `[2]` into `[2, 4]`. Now `new_set = {4, 6}`.

**Second: `value = 3`**

```python
3 | 4 = 7
```

This extends `[1, 2]` into `[1, 2, 4]`. Now `new_set = {4, 6, 7}`.

Update:

```text
current = {4, 6, 7}
result  = {1, 2, 3, 4, 6, 7}
```

### Dry-run summary

| `num` | Previous `current` | New `new_set` | Overall `result` |
|---:|---|---|---|
| 1 | `{}` | `{1}` | `{1}` |
| 2 | `{1}` | `{2, 3}` | `{1, 2, 3}` |
| 4 | `{2, 3}` | `{4, 6, 7}` | `{1, 2, 3, 4, 6, 7}` |

Final answer:

```python
len(result)  # 6
```

## 7. Why is `new_set.add(num)` necessary?

When `num = 4`, extending previous subarrays gives:
- `[2]` becomes `[2, 4]` → OR `6`.
- `[1, 2]` becomes `[1, 2, 4]` → OR `7`.

But `[4]` is also a valid subarray, and its OR is `4`.

So `new_set.add(num)` is needed to include the new one-element subarray.

## 8. Why is the optimized approach faster?

When a subarray is extended, bitwise OR can only turn bits from 0 to 1. It cannot turn a 1 back to 0.

For example:

```text
1       = 001
1 | 2   = 011  (3)
1 | 2|4 = 111  (7)
```

For a fixed ending index, each new distinct OR result must add at least one previously unset bit. Since `arr[i] <= 10^9`, at most 30 bits are needed, so there are at most about 30 distinct OR results ending at any index.

This keeps `current` small.

## 9. Complexity

Let `n` be the array length and `B` the number of bits needed for the maximum value (`B <= 30` here).

- **Time:** `O(n × B)` expected set operations, commonly described as `O(30n)`.
- **Space:** `O(n × B)` for the overall result set, plus `O(B)` for `current`.

The optimized approach avoids the brute-force `O(n²)` traversal.

## 10. Quick revision

| Code | Meaning |
|---|---|
| `current = set()` | Previous ending-position OR results |
| `new_set = set()` | Fresh results for this ending position |
| `new_set.add(num)` | Start a one-element subarray |
| `value | num` | Extend a previous subarray |
| `current = new_set` | Keep results for this index |
| `result.update(current)` | Save results globally |
| `len(result)` | Count distinct answers |

Remember: a subarray is contiguous, `|` means bitwise OR, and a set stores only unique values.
