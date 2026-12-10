# Permutations in Which N People Can Occupy R Seats (nPr)

## 1. Problem Statement

You are given two integers:

- `n` = total number of people
- `r` = total number of seats

Find the number of ways in which `r` seats can be occupied by `n` people. Each seat gets one person, and **order matters**.

Return the answer modulo `10^9 + 7`.

Example: `n = 5, r = 3` gives `60`.

---

## 2. Understand the Logic With People and Seats

Imagine 5 people: `A, B, C, D, E` and 3 seats.

- Seat 1: Any of the 5 people can sit there → **5 choices**.
- Seat 2: One person is already seated, so 4 remain → **4 choices**.
- Seat 3: Two people are already seated, so 3 remain → **3 choices**.

Multiply the choices:

\[
5 \times 4 \times 3 = 60
\]

So there are **60 arrangements**.

## 3. What Is a Permutation?

A permutation is an arrangement where **order matters**.

For example, these are different arrangements:

```text
Seat 1 = A, Seat 2 = B, Seat 3 = C
Seat 1 = B, Seat 2 = A, Seat 3 = C
```

The same people are sitting, but their seat positions have changed. Therefore, the arrangements are different.

## 4. Formula

\[
{}^nP_r = \frac{n!}{(n-r)!}
\]

For `n = 5` and `r = 3`:

\[
{}^5P_3 = \frac{5!}{(5-3)!}
= \frac{5 \times 4 \times 3 \times 2 \times 1}{2 \times 1}
= 5 \times 4 \times 3
= 60
\]

**Easy way to remember:** Multiply exactly `r` numbers, starting from `n` and counting backwards.

## 5. Python Code With Detailed Comments

```python
class Solution:
    def nPr(self, n, r):

        # Modulo value define kar rahe hain.
        # Answer bahut bada ho sakta hai, isliye modulo use karenge.
        MOD = 10**9 + 7

        # Agar seats (r), people (n) se zyada hain,
        # toh har seat par alag person nahi baith sakta.
        # Isliye answer 0 hoga.
        if r > n:
            return 0

        # Answer ko 1 se start kar rahe hain.
        # Multiplication ke liye 1 initial value hoti hai.
        ans = 1

        # Loop exactly r times chalega.
        # range(r) mein i ki values 0 se r-1 tak hoti hain.
        for i in range(r):

            # Har iteration mein ek available choice multiply hogi.
            # n - i se numbers milenge: n, n-1, n-2, ...
            # MOD lene se answer modulo 10^9 + 7 ke andar rahega.
            ans = (ans * (n - i)) % MOD

        # Saari r choices multiply hone ke baad final answer return karo.
        return ans
```

## 6. Understand Each Important Line

### Modulo

```python
MOD = 10**9 + 7
```

- `**` Python mein power operator hai.
- `10**9` means \(10^9\), or 1,000,000,000.
- So `MOD` is 1,000,000,007.

```python
ans = (ans * (n - i)) % MOD
```

- `n - i` gives the next number of choices.
- `ans * (n - i)` multiplies the choices.
- `% MOD` stores the remainder after division by `MOD`.

### Impossible case

```python
if r > n:
    return 0
```

If there are fewer people than seats, every seat cannot be occupied by a different person. So the answer is 0.

### Initial answer

```python
ans = 1
```

We start multiplication with 1. Multiplying by 1 does not change the result.

### Loop

```python
for i in range(r):
```

If `r = 3`, `range(3)` produces `0, 1, 2`. Therefore, the loop runs 3 times.

### Main calculation

```python
ans = (ans * (n - i)) % MOD
```

If `n = 5`, the values of `n - i` are:

- When `i = 0`: `5 - 0 = 5`
- When `i = 1`: `5 - 1 = 4`
- When `i = 2`: `5 - 2 = 3`

So we multiply `5 × 4 × 3`.

## 7. Complete Dry Run: n = 5, r = 3

Initially:

```text
MOD = 1000000007
ans = 1
```

| Iteration | `i` | `n - i` | Calculation | New `ans` |
|---|---:|---:|---|---:|
| 1 | 0 | 5 | `(1 × 5) % MOD` | 5 |
| 2 | 1 | 4 | `(5 × 4) % MOD` | 20 |
| 3 | 2 | 3 | `(20 × 3) % MOD` | 60 |

After the loop, `return ans` returns **60**.

## 8. Another Example: n = 6, r = 4

There are 6 people and 4 seats:

- Seat 1: 6 choices
- Seat 2: 5 choices
- Seat 3: 4 choices
- Seat 4: 3 choices

\[
6 \times 5 \times 4 \times 3 = 360
\]

| `i` | `n - i` | `ans` after multiplication |
|---:|---:|---:|
| 0 | 6 | 6 |
| 1 | 5 | 30 |
| 2 | 4 | 120 |
| 3 | 3 | 360 |

Output: **360**

## 9. Edge Cases

| Input | Explanation | Output |
|---|---|---:|
| `n = 5, r = 3` | `5 × 4 × 3` | 60 |
| `n = 6, r = 4` | `6 × 5 × 4 × 3` | 360 |
| `n = 3, r = 4` | More seats than people | 0 |
| `n = 5, r = 0` | No seats to fill; loop does not run, so `ans` stays 1 | 1 |
| `n = 4, r = 1` | One seat has 4 possible people | 4 |

## 10. Why Not Calculate Factorials Directly?

The formula uses factorials, but we do not need to calculate the full factorials. We can directly multiply only the `r` required numbers:

```text
n × (n-1) × (n-2) × ... × (n-r+1)
```

This takes only `r` loop iterations.

## 11. Complexity

- **Time Complexity: O(r)** — the loop runs exactly `r` times.
- **Auxiliary Space Complexity: O(1)** — only a fixed number of variables are used.

## 12. Quick Revision

1. Permutation means **order matters**.
2. First seat has `n` choices.
3. Every next seat has one fewer choice.
4. Multiply exactly `r` numbers, starting from `n`.
5. `range(r)` gives values from `0` to `r-1`.
6. `n - i` gives `n, n-1, n-2, ...`.
7. `% MOD` applies modulo `10^9 + 7`.
8. If `r > n`, return `0`.

**One-line logic:** Answer = `n × (n-1) × (n-2) × ...` for exactly `r` factors.
