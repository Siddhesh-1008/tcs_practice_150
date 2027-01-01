# 935. Find Non-Repeating Characters in a String

## Problem

You are given a string `s` containing lowercase English letters (`a` to `z`).

Find all characters that appear **exactly once** and return them in the order they first appear in the original string.

Return the result as a comma-separated string. If no character appears exactly once, return an empty string.

## Examples

| Input | Output |
|---|---|
| `"google"` | `"l,e"` |
| `"yahoo"` | `"y,a,h"` |
| `"programming"` | `"p,o,a,i,n"` |
| `"aabb"` | `""` |

## Python solution (your Hash Map approach, with comments)

```python
class Solution:
    def nonRepeatingChars(self, s):

        # Create an empty dictionary to store character frequencies.
        # key   = character
        # value = number of times that character appears
        freq = {}

        # Traverse the string and count each character.
        for ch in s:

            # If the character is already in the dictionary,
            # increase its frequency by 1.
            if ch in freq:
                freq[ch] += 1

            # Otherwise, this is the first occurrence.
            # Add the character with frequency 1.
            else:
                freq[ch] = 1

        # Create an empty list to store non-repeating characters.
        ans = []

        # Traverse dictionary items in insertion order.
        # key is the character and value is its frequency.
        for key, value in freq.items():

            # A frequency of exactly 1 means the character
            # appears only once in the string.
            if value == 1:

                # Add the character to the answer list.
                ans.append(key)

        # Join the characters using commas.
        # Example: ['l', 'e'] becomes "l,e".
        return ",".join(ans)
```

## Dry run: `s = "google"`

### Step 1: Build the frequency dictionary

Read the string character by character:

| Character read | Dictionary after processing |
|---|---|
| `g` | `{'g': 1}` |
| `o` | `{'g': 1, 'o': 1}` |
| `o` | `{'g': 1, 'o': 2}` |
| `g` | `{'g': 2, 'o': 2}` |
| `l` | `{'g': 2, 'o': 2, 'l': 1}` |
| `e` | `{'g': 2, 'o': 2, 'l': 1, 'e': 1}` |

Final frequency dictionary:

```python
{'g': 2, 'o': 2, 'l': 1, 'e': 1}
```

### Step 2: Pick characters with frequency 1

| Dictionary key | Frequency | Action |
|---|---:|---|
| `g` | 2 | Skip |
| `o` | 2 | Skip |
| `l` | 1 | Add `l` |
| `e` | 1 | Add `e` |

Now:

```python
ans = ['l', 'e']
```

### Step 3: Join with commas

```python
return ",".join(ans)
```

Output:

```text
l,e
```

## Dry run: `s = "programming"`

Frequency dictionary:

```python
{
    'p': 1,
    'r': 2,
    'o': 1,
    'g': 2,
    'a': 1,
    'm': 2,
    'i': 1,
    'n': 1
}
```

Characters with frequency exactly 1, in insertion order:

```python
ans = ['p', 'o', 'a', 'i', 'n']
```

Output:

```text
p,o,a,i,n
```

## Important concepts

### 1. What does `freq[ch] += 1` mean?

It increases the stored frequency of character `ch` by one.

For example, if `freq['o']` is `1`, then:

```python
freq['o'] += 1
```

changes it to `2`.

### 2. What does `freq.items()` return?

It lets us loop through dictionary key-value pairs.

For example:

```python
freq = {'g': 2, 'o': 2, 'l': 1}
```

Then:

```python
for key, value in freq.items():
    print(key, value)
```

prints:

```text
g 2
o 2
l 1
```

### 3. Why does the answer keep the original order?

Python dictionaries preserve insertion order. A character's key is inserted when it first appears in the string. Therefore, iterating through `freq.items()` follows the order of each character's first appearance.

For this problem, that gives the required order of non-repeating characters.

### 4. Why use `",".join(ans)`?

The list:

```python
['l', 'e']
```

becomes the comma-separated string:

```text
l,e
```

If `ans` is empty, `",".join(ans)` returns an empty string.

## Common mistakes

1. Using `value > 1` instead of `value == 1`. The question asks for characters appearing exactly once.
2. Returning the list directly instead of a comma-separated string.
3. Sorting the characters. Sorting changes their original order.
4. Checking only whether a character exists. You must check its frequency.
5. Forgetting that repeated characters should be added only once to the result—and only when their total frequency is exactly 1.

## Complexity analysis

Let `n` be the length of the string.

- **Time complexity:** `O(n)` — one pass counts frequencies and one pass checks the dictionary. Joining the result takes at most `O(n)`.
- **Auxiliary space complexity:** `O(1)` — the constraints allow only 26 possible lowercase English letters, so the frequency dictionary has at most 26 entries. The answer contains at most 26 characters.

## Quick revision

- Dictionary stores: `character -> frequency`.
- Count character: `freq[ch] += 1`.
- Non-repeating condition: `value == 1`.
- Preserve order: iterate through `freq.items()` (Python dictionaries preserve insertion order).
- Comma-separated output: `",".join(ans)`.
