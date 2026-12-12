# Express Number as Sum of Two Primes

## Problem
Given an integer `n`, determine whether it can be expressed as the sum of two prime numbers. Return `True` if such a pair exists; otherwise return `False`.

## Examples
- `n = 74` → `True`, because `74 = 3 + 71` and both numbers are prime.
- `n = 11` → `False`, because no two prime numbers add up to 11.

## Approach: Sieve of Eratosthenes
First, create a Boolean list to store whether each number from `0` to `n` is prime.
- `prime[x] == True` means `x` is prime.
- `prime[x] == False` means `x` is not prime.

Use the Sieve of Eratosthenes to mark composite numbers. Then check whether `i` and `n-i` are both prime.

## Python Code with Comments

```python
class Solution:
    def is_sum_of_two_primes(self, n):

        # Step 1: Create a list of size n+1.
        # Initially, mark all numbers as False.
        # The index represents the number itself.
        prime = [False] * (n + 1)

        # Step 2: Initially mark numbers from 2 to n as prime.
        for i in range(2, n + 1):
            prime[i] = True

        # Step 3: Apply Sieve of Eratosthenes.
        # We only need to process numbers while i*i <= n.
        i = 2
        while i * i <= n:

            # If i is still marked as prime,
            # mark all its multiples as non-prime.
            if prime[i] == True:

                # Start marking from i*i.
                j = i * i

                # Mark multiples of i up to n as False.
                while j <= n:
                    prime[j] = False

                    # Move to the next multiple of i.
                    j += i

            # Move to the next number.
            i += 1

        # Step 4: Check whether two prime numbers add up to n.
        for i in range(2, n + 1):

            # Calculate the second number.
            second = n - i

            # Check whether both numbers are prime.
            if prime[i] and prime[n - i]:
                return True

        # No valid pair was found.
        return False
```

## How the Sieve Works
1. Create a Boolean list of size `n + 1`.
2. Mark every number from `2` to `n` as `True` initially.
3. Start with `i = 2`.
4. If `i` is still prime, mark its multiples starting from `i * i` as `False`.
5. Continue until `i * i` becomes greater than `n`.
6. The remaining `True` positions represent prime numbers.

### Why start marking from `i * i`?
Smaller multiples of `i` have already been marked by smaller prime factors. For example, when `i = 3`, `6` has already been marked as non-prime by `2`, so we can start marking from `3 * 3 = 9`.

## Dry Run: n = 74

| `i` | `second = 74 - i` | Is `i` prime? | Is `second` prime? |
|---:|---:|---|---|
| 2 | 72 | Yes | No |
| 3 | 71 | Yes | Yes |

Both `3` and `71` are prime, so the function returns `True`.

**Result:** `3 + 71 = 74`

## Dry Run: n = 11

| `i` | `second = 11 - i` | Are both prime? |
|---:|---:|---|
| 2 | 9 | No |
| 3 | 8 | No |
| 4 | 7 | No |
| 5 | 6 | No |

No valid pair is found, so the function returns `False`.

## Important Python Concepts

| Code | Meaning |
|---|---|
| `[False] * (n + 1)` | Creates a list with `n + 1` False values. |
| `prime[i] = True` | Marks number `i` as prime initially. |
| `while i * i <= n` | Processes sieve factors up to the square root of `n`. |
| `j = i * i` | Starts marking multiples from the square of `i`. |
| `j += i` | Moves to the next multiple of `i`. |
| `n - i` | Finds the second number needed to make the sum `n`. |
| `prime[i] and prime[n-i]` | Checks whether both numbers are prime. |

## Optimization: Check Only Half the Range

A pair `(a, b)` and `(b, a)` represents the same sum. Therefore, after generating the sieve, we only need to check `i` from `2` through `n // 2`:

```python
for i in range(2, n // 2 + 1):
    second = n - i

    if prime[i] and prime[second]:
        return True

return False
```

This reduces the pair-checking loop from approximately `n` iterations to approximately `n / 2` iterations.

## Complexity Analysis

Let `n` be the input number.

| Operation | Time Complexity |
|---|---|
| Initialize the Boolean list | `O(n)` |
| Sieve of Eratosthenes | `O(n log log n)` |
| Check possible prime pairs | `O(n)` |
| **Overall** | **`O(n log log n)`** |

**Space Complexity:** `O(n)` for the Boolean list.

## Quick Revision
- Use Sieve of Eratosthenes to precompute prime status from `0` to `n`.
- `True` means prime; `False` means not prime.
- For each candidate `i`, the required second number is `n - i`.
- If both `prime[i]` and `prime[n-i]` are `True`, return `True`.
- If no pair is found, return `False`.
- Check only up to `n // 2` to avoid checking reversed duplicate pairs.
