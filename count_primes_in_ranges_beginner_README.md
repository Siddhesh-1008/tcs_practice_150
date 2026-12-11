# 268. Count Primes in Range L to R

## Problem
Given `queries`, where each query is `[L, R]`, count prime numbers in the inclusive range from L to R. Return one count for each query.

Example:
```python
queries = [[2, 5], [4, 7]]
# Output: [3, 2]
```
- `[2, 5]` contains 2, 3, 5 → 3 primes.
- `[4, 7]` contains 5, 7 → 2 primes.

## Beginner approach
For every query:
1. Read `L` and `R`.
2. Check every number from `L` through `R`.
3. Test whether that number is prime.
4. Increase the count when it is prime.
5. Append the count for that range to the result.

## Python code with detailed comments

```python
class Solution:
    def countPrimes(self, queries):

        # Ek empty list banayenge jisme har query ka answer store hoga.
        result = []

        # queries ke andar multiple ranges hain.
        # Har range se L (starting number) aur R (ending number) nikalenge.
        for L, R in queries:

            # Current range mein prime numbers count karne ke liye
            # count ko initially 0 rakhenge.
            count = 0

            # L se R tak har number ko ek-ek karke check karenge.
            # R + 1 isliye likha hai kyunki Python range()
            # ka ending number include nahi karta.
            for num in range(L, R + 1):

                # Initially assume kar rahe hain ki current number prime hai.
                is_prime = True

                # Prime number 1 se greater hona chahiye.
                # Isliye 0 aur 1 prime nahi hote.
                if num < 2:
                    is_prime = False

                # Check karenge ki num kisi doosre number se
                # completely divide hota hai ya nahi.
                # 2 se lekar num - 1 tak divisors check karenge.
                for i in range(2, num):

                    # Agar remainder 0 hai, iska matlab num
                    # completely i se divide ho raha hai.
                    # Toh num prime number nahi hai.
                    if num % i == 0:
                        is_prime = False

                        # Ek divisor mil gaya, toh aage check
                        # karne ki zarurat nahi hai.
                        # Loop ko immediately stop kar denge.
                        break

                # Agar is_prime abhi bhi True hai,
                # toh current number prime hai.
                if is_prime:

                    # Prime number milne par count ko 1 increase karenge.
                    count += 1

            # Current range ka total prime count result list mein add karenge.
            result.append(count)

        # Sabhi queries process hone ke baad final answers return karenge.
        return result
```

## Important Python concepts

### `for L, R in queries`
For `queries = [[2, 5], [4, 7]]`, the loop runs twice:
- First time: `L = 2`, `R = 5`
- Second time: `L = 4`, `R = 7`

Python unpacks each two-element inner list into `L` and `R`.

### `range(L, R + 1)`
Python's `range()` excludes its ending value. Adding 1 makes R included.
For example, `range(2, 5 + 1)` produces `2, 3, 4, 5`.

### `is_prime = True`
We initially assume the current number is prime. If we find a divisor, we change it to `False`.

### `num % i == 0`
`%` gives the remainder:
- `7 % 2 = 1`: 7 is not divisible by 2.
- `8 % 2 = 0`: 8 is divisible by 2, so it is not prime.

### `break`
As soon as a divisor is found, stop checking further divisors for that number.

### `count += 1`
Same as `count = count + 1`. It increases the prime count by one.

### `result.append(count)`
Stores the count for the current query in the result list.

## Dry run: Example 1

Input:
```python
queries = [[2, 5], [4, 7]]
```

First query: `[2, 5]`

| num | Divisibility check | Prime? | count |
|---:|---|---|---:|
| 2 | No divisor found | Yes | 1 |
| 3 | No divisor found | Yes | 2 |
| 4 | `4 % 2 == 0` | No | 2 |
| 5 | No divisor found | Yes | 3 |

First answer = 3. `result` becomes `[3]`.

Second query: `[4, 7]`. Count starts again from 0.

| num | Divisibility check | Prime? | count |
|---:|---|---|---:|
| 4 | `4 % 2 == 0` | No | 0 |
| 5 | No divisor found | Yes | 1 |
| 6 | `6 % 2 == 0` | No | 1 |
| 7 | No divisor found | Yes | 2 |

Second answer = 2. Final result:

```python
[3, 2]
```

## Dry run: Example 2

```python
queries = [[1, 7], [3, 7]]
# [1, 7] -> primes 2, 3, 5, 7 -> 4
# [3, 7] -> primes 3, 5, 7 -> 3
# Output: [4, 3]
```

Remember: 1 is not prime.

## Complexity

Let `Q` be the number of queries and `M` be the maximum right endpoint.
- **Worst-case time:** `O(Q × M²)` as a simple upper bound when ranges are bounded by M. Each number may require checking divisors up to that number.
- **Auxiliary space:** `O(1)` excluding the output list.
- **Output space:** `O(Q)` for one answer per query.

This is the beginner-friendly approach. It can be slow for large ranges or many queries. A faster solution can use Sieve of Eratosthenes and Prefix Sum.

## Quick revision

| Code | Meaning |
|---|---|
| `for L, R in queries` | Read each range |
| `count = 0` | Start this range's count at zero |
| `range(L, R + 1)` | Visit every number from L through R |
| `is_prime = True` | Initially assume the number is prime |
| `if num < 2` | 0 and 1 are not prime |
| `num % i == 0` | Check whether num is divisible by i |
| `is_prime = False` | Mark it as not prime |
| `break` | Stop checking divisors for this number |
| `count += 1` | Increase count when a prime is found |
| `result.append(count)` | Store this range's answer |
| `return result` | Return answers for all queries |

**One-line logic:** For every query, check each number from L to R; if it is prime, increase the count, then store that count in the result list.
