# Prime Factorisation of Each Number in Queries

## Problem
Given an integer array `queries`, return the prime factorization of every number in sorted order. Repeated prime factors must be included.

Example:
```python
queries = [15, 20]
# Output: [[3, 5], [2, 2, 5]]
```

## Python Solution — Same Square-Root Approach

```python
class Solution:
    def primeFactors(self, queries):

        # This list stores the prime factorization
        # of every number present in the queries array.
        res = []

        # Process each number one by one.
        for n in queries:

            # Start checking from 2, the smallest prime number.
            i = 2

            # This list stores the prime factors of the current number.
            factors = []

            # Check possible divisors only up to the square root of n.
            # i * i <= n is equivalent to i <= sqrt(n).
            while i * i <= n:

                # Check whether i divides n completely.
                if n % i == 0:

                    # Keep dividing by i while it divides n.
                    # This inner while loop includes repeated factors.
                    while n % i == 0:

                        # Add one occurrence of the prime factor i.
                        factors.append(i)

                        # Remove this factor from n using integer division.
                        n = n // i

                # Move to the next possible divisor.
                i += 1

            # If n is still greater than 1, the remaining n is prime.
            if n > 1:
                factors.append(n)

            # Store this number's complete factorization in the final result.
            # IMPORTANT: This must stay inside the outer for loop.
            res.append(factors)

        # Return the factorization of all numbers.
        return res
```

## Logic Step by Step

1. Create `res` to store the answer for every input number.
2. Visit each number `n` in `queries`.
3. Create an empty `factors` list and start with `i = 2`.
4. Check divisors while `i * i <= n`.
5. If `n % i == 0`, repeatedly append `i` and divide `n` by `i`.
6. Increment `i` to check the next possible divisor.
7. After the loop, if `n > 1`, append the remaining prime factor.
8. Append the current `factors` list to `res`.
9. Return `res`.

## Important Python Expressions

| Expression | Meaning |
|---|---|
| `n % i == 0` | Checks whether `n` is completely divisible by `i`. |
| `n // i` | Integer division; removes one occurrence of factor `i` from `n`. |
| `while n % i == 0` | Repeats while the same factor divides `n`, capturing duplicates. |
| `i * i <= n` | Checks possible divisors only up to the square root. |
| `factors.append(i)` | Adds one occurrence of a factor to the current list. |
| `res.append(factors)` | Stores the current number's factor list in the overall result. |
| `if n > 1` | Adds the remaining prime factor, if one remains. |

## Dry Run 1: n = 12

Initial values: `n = 12`, `i = 2`, `factors = []`.

| Step | i | Operation | Current n | factors |
|---|---:|---|---:|---|
| 1 | 2 | 12 is divisible by 2; append 2 and divide | 6 | `[2]` |
| 2 | 2 | 6 is divisible by 2; append 2 and divide | 3 | `[2, 2]` |
| 3 | 2 | 3 is not divisible by 2; increment i | 3 | `[2, 2]` |

Now `i = 3`; `3 * 3 <= 3` is false, so the loop stops. Since the remaining `n = 3` is greater than 1, append it.

Prime factors of 12:
```python
[2, 2, 3]
```

## Dry Run 2: queries = [15, 20]

**For 15:**
- 2 does not divide 15.
- 3 divides 15: append 3; remaining `n = 5`.
- The loop stops; append remaining 5.

Factors: `[3, 5]`

**For 20:**
- 2 divides 20: append 2; remaining `n = 10`.
- 2 divides 10: append another 2; remaining `n = 5`.
- 2 no longer divides 5.
- The loop stops; append remaining 5.

Factors: `[2, 2, 5]`

Final output:
```python
[[3, 5], [2, 2, 5]]
```

## Why Is the Inner `while` Loop Needed?

A single `if` would add a factor only once. Prime factorization must include repeated factors.

For example:
```python
20 = 2 * 2 * 5
```

The inner loop adds 2 twice before moving to the next divisor.

## Why Check `if n > 1` at the End?

After removing smaller factors, the remaining number may itself be prime. For example, after removing 3 from 15, the remaining number is 5. It must also be added.

## Why Must `res.append(factors)` Be Inside the `for` Loop?

- `factors` contains the factors of one current number.
- `res` contains the factor lists for all numbers.
- Therefore, append each `factors` list before moving to the next query.

## Complexity Analysis

Let `N` be the value of one query.

- **Time:** `O(sqrt(N))` per number in the worst case.
- **Auxiliary space:** `O(K)` for the current factor list, where `K` is the number of prime factors including repetitions. The output list is excluded.

## Quick Revision

- `res` = answers for all input numbers.
- `factors` = factors of the current number.
- Start checking from `i = 2`.
- `i * i <= n` = check only up to square root.
- Inner `while n % i == 0` = include repeated factors.
- `n = n // i` = remove one factor.
- `if n > 1` = add the remaining prime factor.
- `res.append(factors)` must be inside the outer `for` loop.
