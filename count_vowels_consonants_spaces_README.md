# Count Vowels, Consonants, and Spaces in a String

## Problem

Given a string `s`, count:
1. Vowels (`a, e, i, o, u`)
2. Consonants (alphabet letters that are not vowels)
3. Spaces / whitespace characters

Return the counts in this order: `[vowel_count, consonant_count, space_count]`.

## Examples

| Input | Output |
|---|---|
| `"Take u forward is Awesome"` | `[10, 11, 4]` |
| `"India won the cricket match"` | `[8, 15, 4]` |
| `"A E I O U"` | `[5, 0, 4]` |
| `"Hello 123!"` | `[2, 3, 1]` |

Digits and punctuation are ignored.

## Python solution (with comments)

```python
class Solution:
    def countVowels(self, s):
        # Store the number of vowels found.
        vowel_count = 0

        # Store the number of consonants found.
        consonant_count = 0

        # Store the number of whitespace characters found.
        space_count = 0

        # All English vowels in lowercase.
        vowels = "aeiou"

        # Visit every character in the input string.
        for ch in s:

            # Check whether the character is whitespace.
            if ch.isspace():
                space_count += 1

            # Only alphabet letters can be vowels or consonants.
            elif ch.isalpha():

                # Convert to lowercase to handle uppercase vowels too.
                if ch.lower() in vowels:
                    vowel_count += 1

                # An alphabet letter that is not a vowel is a consonant.
                else:
                    consonant_count += 1

            # Digits and punctuation are ignored.

        # Return counts in the required order.
        return [vowel_count, consonant_count, space_count]
```

## Dry run

Input: `"A E I O U"`

| Character | Check | Vowels | Consonants | Spaces |
|---|---|---:|---:|---:|
| `A` | Alphabet and vowel | 1 | 0 | 0 |
| ` ` | Whitespace | 1 | 0 | 1 |
| `E` | Alphabet and vowel | 2 | 0 | 1 |
| ` ` | Whitespace | 2 | 0 | 2 |
| `I` | Alphabet and vowel | 3 | 0 | 2 |
| ` ` | Whitespace | 3 | 0 | 3 |
| `O` | Alphabet and vowel | 4 | 0 | 3 |
| ` ` | Whitespace | 4 | 0 | 4 |
| `U` | Alphabet and vowel | 5 | 0 | 4 |

Final output:

```python
[5, 0, 4]
```

## Important Python methods

- `ch.isspace()` checks whitespace characters such as spaces and tabs.
- `ch.isalpha()` checks whether the character is an alphabet letter.
- `ch.lower()` converts an uppercase letter to lowercase.
- `ch.lower() in vowels` checks whether the character is a vowel.

## Common mistakes

1. **Checking only lowercase vowels:** Use `ch.lower()` so uppercase vowels are counted too.
2. **Counting digits as consonants:** Check `ch.isalpha()` before classifying a character as a consonant.
3. **Wrong return order:** Return `[vowel_count, consonant_count, space_count]`.
4. **Using `else` for every non-vowel:** Without the `isalpha()` check, digits and punctuation may be incorrectly counted as consonants.

## Complexity analysis

Let `n` be the length of the string.

- **Time complexity:** `O(n)` — each character is checked once.
- **Auxiliary space complexity:** `O(1)` — only a fixed number of counters and a fixed vowel string are used.

## Quick revision

- Vowel: `ch.lower() in "aeiou"`
- Whitespace: `ch.isspace()`
- Alphabet: `ch.isalpha()`
- Consonant: an alphabet letter that is not a vowel.
- Return order: `[vowel_count, consonant_count, space_count]`
