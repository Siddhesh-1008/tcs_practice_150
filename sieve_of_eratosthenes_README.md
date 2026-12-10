# Print All Prime Numbers Till N — Sieve of Eratosthenes

## 1. Problem

Given an integer `N`, find all prime numbers from `2` to `N`.

A prime number is greater than 1 and has exactly two positive divisors: 1 and itself.

Example:
```text
Input: N = 10
Output: [2, 3, 5, 7]
```

**Remember:** 1 is not a prime number.

## 2. Basic Idea

The Sieve of Eratosthenes finds primes by crossing out multiples:

1. Initially assume every number from 2 to N is prime.
2. Start with 2.
3. If the current number is still prime, mark all its multiples as not prime.
4. Move to the next number.
5. Stop when `i * i > N`.
6. Numbers still marked `True` are prime.

## 3. Example: N = 10

Initially:
```text
2  3  4  5  6  7  8  9  10
T  T  T  T  T  T  T  T   T
```

- Process 2: mark its multiples 4, 6, 8, 10 as not prime.
- Process 3: mark its multiples starting from 9 as not prime. 6 was already marked.
- Process 4: skip it because it is already marked not prime.
- Stop when `i * i > 10`.

Numbers left as prime: `2, 3, 5, 7`.

## 4. Python Code With Detailed Comments

```python
class Solution:
    def sieve(self, N):

        # N + 1 size ki list banayenge.
        # Initially sabhi values False hongi.
        # Index number ko represent karega.
        prime = [False] * (N + 1)

        # 2 se N tak sabko prime assume karenge.
        for i in range(2, N + 1):
            prime[i] = True

        # Sirf sqrt(N) tak check karna sufficient hai.
        i = 2

        while i * i <= N:

            # Agar i prime hai, toh uske multiples remove karo.
            if prime[i] == True:

                # i ke square se marking start karenge.
                j = i * i

                # N tak ke multiples ko not prime mark karenge.
                while j <= N:
                    prime[j] = False

                    # Next multiple par jao.
                    j += i

            # Next number check karo.
            i += 1

        # Jo numbers abhi bhi True hain, wahi prime hain.
        result = []

        for i in range(2, N + 1):
            if prime[i] == True:
                result.append(i)

        return result
```

## 5. Important Lines Explained

### `prime = [False] * (N + 1)`

If `N = 10`, this creates 11 positions: indices 0 through 10. We need index 10 also, so the list size is `N + 1`.

### `prime[i] = True`

We initially assume every number from 2 to N is prime. Later, we cross out composite numbers by changing their values to `False`.

### `while i * i <= N`

We only need to process factors up to the square root of N.

For example, when `N = 36`, we process up to `i = 6`, because `6 * 6 = 36`. At `i = 7`, `7 * 7 = 49`, which is greater than 36.

Why is this enough? Every composite number has at least one factor less than or equal to its square root.

### `if prime[i] == True`

If `i` has already been marked `False`, it is not prime. Skip it. If it is still `True`, process its multiples.

### `j = i * i`

Start marking from the square of `i`.

For `i = 3`, multiples are `6, 9, 12, 15, ...`. But 6 was already marked while processing 2. So start from `3 * 3 = 9` to avoid repeating work.

### `while j <= N`

Keep marking multiples only while they are within the limit N.

### `prime[j] = False`

The number `j` is divisible by `i`, so it is not prime.

### `j += i`

Move to the next multiple.

For `i = 3`, starting at 9:
```text
j = 9
j = 9 + 3 = 12
j = 12 + 3 = 15
j = 15 + 3 = 18
```

## 6. Dry Run: N = 10

After initialization, numbers 2 to 10 are all `True`.

| Current `i` | Is `prime[i]` true? | Action |
|---:|---|---|
| 2 | Yes | Mark 4, 6, 8, 10 as False |
| 3 | Yes | Mark 9 as False (6 was already marked) |
| 4 | No | Skip; then `4 * 4 > 10`, so stop |

Final status:

| Number | Value | Result |
|---:|---|---|
| 2 | True | Prime |
| 3 | True | Prime |
| 4 | False | Not prime |
| 5 | True | Prime |
| 6 | False | Not prime |
| 7 | True | Prime |
| 8 | False | Not prime |
| 9 | False | Not prime |
| 10 | False | Not prime |

The final loop collects the numbers whose value is `True`.

Output:
```text
[2, 3, 5, 7]
```

## 7. Why Is 1 Not Prime?

A prime number has exactly two positive divisors: 1 and itself. The number 1 has only one positive divisor, so it is not prime. That is why we start from 2.

## 8. Complexity

- **Time Complexity:** `O(N log log N)` for the sieve marking process. The final collection loop takes `O(N)` and does not change the overall complexity.
- **Space Complexity:** `O(N)` because the boolean list stores values for indices 0 through N.

## 9. Quick Revision

| Code | Meaning |
|---|---|
| `prime = [False] * (N + 1)` | Create a boolean list for indices 0 to N |
| `prime[i] = True` | Initially assume `i` is prime |
| `while i * i <= N` | Process factors up to square root of N |
| `if prime[i] == True` | Process only numbers still marked prime |
| `j = i * i` | Start marking from the square of i |
| `while j <= N` | Mark only within the limit |
| `prime[j] = False` | Mark a multiple as not prime |
| `j += i` | Move to the next multiple |
| `result.append(i)` | Add a prime number to the result |

**One-line logic:** Assume all numbers from 2 to N are prime, then cross out the multiples of each prime. The numbers left are prime.
