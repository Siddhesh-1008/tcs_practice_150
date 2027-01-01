# 782. Maximum Occurring Character in a String

## Problem

Given a string `s` containing lowercase English letters (`a` to `z`), return the character that occurs the maximum number of times.

If multiple characters share the highest frequency, return the **lexicographically smallest** character.

## Examples

| Input | Output | Explanation |
|---|---|---|
| `"takeuforward"` | `"a"` | `a` and `r` both occur twice; `a` is alphabetically smaller. |
| `"apple"` | `"p"` | `p` occurs twice, more than the other characters. |
| `"zzxyyy"` | `"y"` | `y` occurs three times, the highest frequency. |

## Python solution — Hash Map (with detailed comments)

```python
class Solution:
    def maxOccurringChar(self, s):

        # Step 1: Create an empty dictionary.
        # It stores each character and how many times it appears.
        freq = {}

        # Step 2: Traverse the string character by character.
        for ch in s:

            # If the character is already in the dictionary,
            # increase its frequency by 1.
            if ch in freq:
                freq[ch] += 1

            # If the character appears for the first time,
            # initialize its frequency as 1.
            else:
                freq[ch] = 1

        # Step 3: Initialize the highest frequency found so far.
        max_freq = 0

        # This variable stores the character that will be returned.
        ans = ""

        # Step 4: Traverse the dictionary.
        # key   = character
        # value = frequency of that character
        for key, value in freq.items():

            # If this character has a frequency greater than
            # the highest frequency found so far:
            if value > max_freq:

                # Update the highest frequency.
                max_freq = value

                # Store this character as the current answer.
                ans = key

            # If its frequency equals the current maximum,
            # there is a tie.
            elif value == max_freq:

                # Choose the lexicographically smaller character.
                # Example: min('a', 'r') returns 'a'.
                ans = min(ans, key)

        # Step 5: Return the maximum-occurring character.
        return ans
```

## Dry run 1 — `s = "takeuforward"`

### Step 1: Build the frequency dictionary

```python
{
    't': 1,
    'a': 2,
    'k': 1,
    'e': 1,
    'u': 1,
    'f': 1,
    'o': 1,
    'r': 2,
    'w': 1,
    'd': 1
}
```

### Step 2: Find the maximum frequency

Start with:

```python
max_freq = 0
ans = ""
```

| Character (`key`) | Frequency (`value`) | Action | `max_freq` | `ans` |
|---|---:|---|---:|---|
| `t` | 1 | New maximum | 1 | `t` |
| `a` | 2 | New maximum | 2 | `a` |
| `k` | 1 | Lower frequency, skip | 2 | `a` |
| `e` | 1 | Lower frequency, skip | 2 | `a` |
| `u` | 1 | Lower frequency, skip | 2 | `a` |
| `f` | 1 | Lower frequency, skip | 2 | `a` |
| `o` | 1 | Lower frequency, skip | 2 | `a` |
| `r` | 2 | Tie; compare `a` and `r` | 2 | `a` |
| `w` | 1 | Lower frequency, skip | 2 | `a` |
| `d` | 1 | Lower frequency, skip | 2 | `a` |

When we reach `r`, its frequency is also 2. So:

```python
ans = min('a', 'r')  # 'a'
```

Output:

```text
a
```

## Dry run 2 — `s = "zzxyyy"`

### Step 1: Frequency dictionary

```python
{
    'z': 2,
    'x': 1,
    'y': 3
}
```

### Step 2: Find the maximum

| Character | Frequency | Action | `max_freq` | `ans` |
|---|---:|---|---:|---|
| `z` | 2 | New maximum | 2 | `z` |
| `x` | 1 | Lower frequency, skip | 2 | `z` |
| `y` | 3 | New maximum | 3 | `y` |

Output:

```text
y
```

## Important concepts

### 1. What does `freq[ch] += 1` do?

It increases the stored count for character `ch` by one.

For example, if `freq['p']` is `1`, then:

```python
freq['p'] += 1
```

changes the count to `2`.

### 2. What do `key` and `value` mean in `freq.items()`?

For a dictionary such as:

```python
freq = {'a': 2, 'r': 2, 't': 1}
```

- `key` is the character (`'a'`, `'r'`, `'t'`).
- `value` is its frequency (`2`, `2`, `1`).

### 3. Why use `value > max_freq`?

It means we have found a character that occurs more often than the current answer. Update both `max_freq` and `ans`.

### 4. Why use `value == max_freq`?

It means two characters share the highest frequency. The problem says to return the lexicographically smallest one, so compare them using:

```python
ans = min(ans, key)
```

For lowercase English letters, lexicographical order follows alphabetical order: `a < b < c < ... < z`.

## Common mistakes

1. Using `>=` instead of separate `>` and `==` checks. This can overwrite the answer on a tie without comparing alphabetically.
2. Forgetting the tie-breaking rule. The most frequent character is not always the first one encountered.
3. Comparing frequencies instead of characters in the tie case. Use `min(ans, key)`.
4. Updating `ans` without updating `max_freq` when a new maximum is found.
5. Returning the frequency instead of the character.

## Complexity analysis

Let `n` be the length of the string.

- **Time complexity:** `O(n)` — one pass counts frequencies and a second pass checks the dictionary. There are at most 26 dictionary entries.
- **Auxiliary space complexity:** `O(1)` — only 26 lowercase English letters are possible, so the dictionary stores at most 26 entries.

## Quick revision

- Count characters: `freq[ch] += 1`
- New maximum: `if value > max_freq`
- Tie: `elif value == max_freq`
- Tie-breaker: `ans = min(ans, key)`
- Return: `ans`
