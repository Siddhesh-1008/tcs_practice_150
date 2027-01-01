# 794. Remove Characters from First String Present in the Second String

## Problem

You are given two strings, `str1` and `str2`.

Remove every character from `str1` that is also present in `str2`. Preserve the relative order of the remaining characters from `str1`.

Characters in `str2` may appear in any order and may repeat.

## Examples

| `str1` | `str2` | Output |
|---|---|---|
| `"abcdef"` | `"cefz"` | `"abd"` |
| `"xyzpw"` | `"lmno"` | `"xyzpw"` |
| `"hello"` | `"aeiou"` | `"hll"` |

## Python solution — Hash Set (with comments and examples)

```python
class Solution:
    def removeChars(self, str1, str2):

        # Example 1:
        # str1 = "abcdef"
        # str2 = "cefz"

        # Step 1: Convert str2 into a set.
        # A set stores unique characters and supports fast membership checks.
        remove_set = set(str2)

        # For Example 1:
        # remove_set = {'c', 'e', 'f', 'z'}

        # Step 2: Create an empty string to store characters we want to keep.
        ans = ""

        # Step 3: Traverse str1 from left to right.
        for ch in str1:

            # Step 4: If the current character is NOT in str2,
            # keep it in the answer.
            if ch not in remove_set:
                ans += ch

            # Otherwise, do nothing: that character is removed.

        # Step 5: Return the remaining characters.
        # Example 1 returns "abd".
        return ans


# -------------------- Example 1 --------------------

obj = Solution()

str1 = "abcdef"
str2 = "cefz"

result = obj.removeChars(str1, str2)
print(result)  # Output: abd


# -------------------- Example 2 --------------------

str1 = "xyzpw"
str2 = "lmno"

result = obj.removeChars(str1, str2)
print(result)  # Output: xyzpw


# -------------------- Example 3 --------------------

str1 = "hello"
str2 = "aeiou"

result = obj.removeChars(str1, str2)
print(result)  # Output: hll
```

> On some coding platforms, submit only the `Solution` class. The example calls at the bottom are for local testing.

## Dry run — Example 1

Input:

```python
str1 = "abcdef"
str2 = "cefz"
```

First, convert `str2` into a set:

```python
remove_set = {'c', 'e', 'f', 'z'}
```

Now check each character in `str1`:

| Current character | In `remove_set`? | Action | `ans` after action |
|---|---|---|---|
| `a` | No | Keep | `a` |
| `b` | No | Keep | `ab` |
| `c` | Yes | Remove / skip | `ab` |
| `d` | No | Keep | `abd` |
| `e` | Yes | Remove / skip | `abd` |
| `f` | Yes | Remove / skip | `abd` |

Final output:

```text
abd
```

## Dry run — Example 3

Input:

```python
str1 = "hello"
str2 = "aeiou"
```

Set:

```python
remove_set = {'a', 'e', 'i', 'o', 'u'}
```

| Current character | In set? | Action | `ans` |
|---|---|---|---|
| `h` | No | Keep | `h` |
| `e` | Yes | Skip | `h` |
| `l` | No | Keep | `hl` |
| `l` | No | Keep | `hll` |
| `o` | Yes | Skip | `hll` |

Final output:

```text
hll
```

## Important concepts

### 1. Why use `set(str2)`?

A set makes it efficient to check whether a character is present. Duplicate characters in `str2` do not matter because we only need to know whether a character exists there.

### 2. Why use `if ch not in remove_set`?

- If the character is absent from `str2`, keep it.
- If the character is present in `str2`, skip it.

### 3. How is the original order preserved?

We traverse `str1` from left to right and append kept characters in that same order. We do not sort the characters.

## Common mistakes

1. Keeping characters that are in `str2` instead of removing them.
2. Sorting the result, which changes the original order.
3. Removing only one occurrence. Every occurrence in `str1` of a character present in `str2` must be removed.
4. Using a list for repeated membership checks when a set is simpler and faster.
5. Including the example test calls when a platform asks for only the `Solution` class.

## Complexity analysis

Let `n` be the length of `str1` and `m` be the length of `str2`.

- **Time complexity:** `O(n + m)` on average. Creating the set takes `O(m)` and checking all characters in `str1` takes `O(n)` average time.
- **Space complexity:** `O(m)` for the set, plus space for the resulting string.

## Quick revision

- `set(str2)` — prepare characters to remove.
- `ch not in remove_set` — keep this character.
- Traverse `str1` left to right — preserve order.
- Return `ans` — the modified string.
