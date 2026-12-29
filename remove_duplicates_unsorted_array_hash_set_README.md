# Remove Duplicates from an Unsorted Array — Hash Set Approach

## 1. Problem in simple words

You are given an **unsorted array** that may contain duplicate values.

Remove duplicate occurrences, but keep the **first occurrence** of every number. Return the unique elements in the same order in which they first appeared.

Example:

```python
arr = [10, 5, 5, 7, 8, 7, 8, 9]
```

Output:

```python
[10, 5, 7, 8, 9]
```

Why?
- `10` appears once, so keep it.
- `5` appears twice, so keep only its first occurrence.
- `7` appears twice, so keep only its first occurrence.
- `8` appears twice, so keep only its first occurrence.
- `9` appears once, so keep it.

## 2. Approach — Hash Set

Use two data structures:

- `visited` (set): checks whether a number has already appeared.
- `result` (list): stores unique numbers in their original first-occurrence order.

For every number:
1. Check whether it is in `visited`.
2. If it is not present, add it to `visited` and append it to `result`.
3. If it is already present, skip it.

**Why not use only a set?** A set is used for fast membership checking. The `result` list explicitly preserves the first-occurrence order required by the problem.

## 3. Python code with detailed comments

```python
class Solution:
    def remove_duplicates_unsorted(self, arr):

        # Step 1: Create an empty set to track visited elements.
        # A set stores unique values and supports average O(1) lookup.
        visited = set()

        # Step 2: Create an empty list to store unique elements.
        # This list keeps the order of first occurrence.
        result = []

        # Step 3: Traverse every element in the input array.
        for num in arr:

            # Check whether the current number has appeared before.
            if num not in visited:

                # It is the first occurrence:
                # mark the number as visited.
                visited.add(num)

                # Store it in result in its original order.
                result.append(num)

            # Otherwise, it is a duplicate, so skip it.

        # Step 4: Return the list without duplicate occurrences.
        return result


# Driver code
soln = Solution()

# Example: 5, 7, and 8 repeat; their first occurrences are kept.
print(soln.remove_duplicates_unsorted([10, 5, 5, 7, 8, 7, 8, 9]))

# Output: [10, 5, 7, 8, 9]
```

## 4. Dry run

Input:

```python
arr = [10, 5, 5, 7, 8, 7, 8, 9]
```

Initially:

```python
visited = set()
result = []
```

| Step | `num` | Already in `visited`? | Action | `result` after step |
|---:|---:|---|---|---|
| 1 | 10 | No | Add to set and list | `[10]` |
| 2 | 5 | No | Add to set and list | `[10, 5]` |
| 3 | 5 | Yes | Skip duplicate | `[10, 5]` |
| 4 | 7 | No | Add to set and list | `[10, 5, 7]` |
| 5 | 8 | No | Add to set and list | `[10, 5, 7, 8]` |
| 6 | 7 | Yes | Skip duplicate | `[10, 5, 7, 8]` |
| 7 | 8 | Yes | Skip duplicate | `[10, 5, 7, 8]` |
| 8 | 9 | No | Add to set and list | `[10, 5, 7, 8, 9]` |

Final result:

```python
[10, 5, 7, 8, 9]
```

## 5. Another example

Input:

```python
arr = [4, 5, 4, 2, 5, 1, 2]
```

Process:
- Keep `4`.
- Keep `5`.
- Skip the second `4`.
- Keep `2`.
- Skip the second `5`.
- Keep `1`.
- Skip the second `2`.

Output:

```python
[4, 5, 2, 1]
```

The first-occurrence order is preserved. The output is not sorted.

## 6. Brute force vs Hash Set

### Brute force idea

For each input element, search through the `result` list to see whether it is already present. Add it only if it is not found.

- Worst-case time: `O(n²)`.
- Output list space: `O(n)`.

### Hash Set idea

Use `visited` for average O(1) membership checks, avoiding the inner search loop.

| Feature | Brute force | Hash Set |
|---|---|---|
| Duplicate check | Search result list | Check `visited` set |
| Nested loops | Yes | No |
| Average / worst-case time | `O(n²)` | `O(n)` average; worst-case hashing can be higher |
| Extra space | `O(n)` for result | `O(n)` for set and result |
| Preserves first occurrence | Yes | Yes |

## 7. Complexity analysis

Let `n` be the number of elements in the input array.

- **Time:** `O(n)` average. We traverse the array once, and set membership/add operations are average O(1).
- **Space:** `O(n)`. In the worst case, all elements are unique, so both `visited` and `result` can contain `n` elements.

## 8. Common mistakes

1. **Returning `list(set(arr))`:** This does not explicitly preserve the required first-occurrence order.
2. **Appending before checking:** This would add duplicates to `result`.
3. **Forgetting `visited.add(num)`:** Then later duplicates would not be recognized.
4. **Sorting the array:** Sorting changes the original first-occurrence order.
5. **Confusing set and list:** `visited` checks membership; `result` stores the ordered answer.

## 9. Quick revision

Remember this three-line pattern:

```python
if num not in visited:
    visited.add(num)
    result.append(num)
```

- Not visited → first occurrence → keep it.
- Already visited → duplicate → skip it.
- Set checks quickly; list preserves the answer order.

**Memory trick:** Check → Mark visited → Append.
