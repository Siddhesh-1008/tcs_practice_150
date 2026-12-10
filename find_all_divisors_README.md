# Find All Divisors of a Number --- README

## 1. Problem Statement

You are given an integer `n`. Find all numbers that divide `n`
completely and return them in **ascending (sorted) order**.

A divisor is a number that divides another number without leaving a
remainder.

### Examples

  Input      Divisors             Output
  ---------- -------------------- ------------------------
  `n = 6`    1, 2, 3, 6           `[1, 2, 3, 6]`
  `n = 8`    1, 2, 4, 8           `[1, 2, 4, 8]`
  `n = 20`   1, 2, 4, 5, 10, 20   `[1, 2, 4, 5, 10, 20]`

------------------------------------------------------------------------

## 2. Python Code (Your Optimized Approach)

``` python
import math

class Solution:
    def getDivisors(self, n):
        arr = []

        for i in range(1, int(math.sqrt(n)) + 1):

            # 1. Check whether i completely divides n
            if n % i == 0:

                # 2. Add the smaller divisor
                arr.append(i)

                # 3. Calculate and add its paired divisor
                # 4. Avoid adding the same divisor twice (perfect square case)
                if n // i != i:
                    arr.append(n // i)

        # 5. Sort divisors in ascending order
        arr.sort()

        # 6. Return the list of divisors
        return arr
```

------------------------------------------------------------------------

## 3. Understand the Logic Step by Step

### Step 1: `import math`

``` python
import math
```

This imports Python's `math` module. We use `math.sqrt(n)` to calculate
the square root of `n`.

Example:

``` python
math.sqrt(36)  # 6.0
```

### Step 2: Create an empty list

``` python
arr = []
```

This list will store all the divisors we find.

### Step 3: Loop only up to the square root

``` python
for i in range(1, int(math.sqrt(n)) + 1):
```

Why stop at the square root?

Divisors come in pairs. If `i` divides `n`, the paired divisor is
`n // i`.

For example, when `n = 36`:

-   `1 × 36 = 36`
-   `2 × 18 = 36`
-   `3 × 12 = 36`
-   `4 × 9 = 36`
-   `6 × 6 = 36`

The pairs meet at `√36 = 6`. So checking beyond 6 would repeat pairs in
reverse.

`int()` removes the decimal part of the square root, and `+ 1` ensures
the loop includes the integer square-root value when appropriate.

### Step 4: Check whether a number is a divisor

``` python
if n % i == 0:
```

`%` gives the remainder.

-   If `n % i == 0`, then `i` divides `n` completely.
-   If the remainder is not zero, `i` is not a divisor.

### Step 5: Add the smaller divisor

``` python
arr.append(i)
```

If `i` divides `n`, add `i` to the list.

### Step 6: Find the paired divisor using `n // i`

``` python
if n // i != i:
    arr.append(n // i)
```

`//` is integer division. It gives the whole-number quotient.

If `n = 36` and `i = 2`:

``` text
36 // 2 = 18
```

Because `2 × 18 = 36`, 18 is also a divisor. This is why we add
`n // i`.

#### Why check `n // i != i`?

For a perfect square such as 36, when `i = 6`:

``` text
36 // 6 = 6
```

Both paired values are the same. Without the condition, 6 would be added
twice.

### Step 7: Sort the list

``` python
arr.sort()
```

We add divisors in pairs, so they may not be in ascending order.
`sort()` arranges them from smallest to largest.

### Step 8: Return the answer

``` python
return arr
```

Return the sorted list of divisors.

------------------------------------------------------------------------

## 4. Detailed Dry Run --- `n = 20`

First:

``` text
√20 ≈ 4.47
int(√20) = 4
```

Therefore, the loop checks `i = 1, 2, 3, 4`.

    `i`   `20 % i` Is it a divisor?     `20 // i` Values added
  ----- ---------- ------------------ ----------- --------------
      1          0 Yes                         20 1, 20
      2          0 Yes                         10 2, 10
      3          2 No                         --- Nothing
      4          0 Yes                          5 4, 5

Before sorting:

``` python
[1, 20, 2, 10, 4, 5]
```

After `arr.sort()`:

``` python
[1, 2, 4, 5, 10, 20]
```

Final output:

``` text
[1, 2, 4, 5, 10, 20]
```

------------------------------------------------------------------------

## 5. Dry Run --- Perfect Square: `n = 36`

    `i`   `36 % i`   `36 // i` Values added
  ----- ---------- ----------- --------------
      1          0          36 1, 36
      2          0          18 2, 18
      3          0          12 3, 12
      4          0           9 4, 9
      5          1         --- Nothing
      6          0           6 6 only

At `i = 6`, the paired divisor is also 6. The condition `n // i != i` is
false, so 6 is added only once.

Final output:

``` python
[1, 2, 3, 4, 6, 9, 12, 18, 36]
```

------------------------------------------------------------------------

## 6. Important Python Concepts

  -----------------------------------------------------------------------
  Python expression                   Meaning
  ----------------------------------- -----------------------------------
  `math.sqrt(n)`                      Calculates square root of `n`

  `int(...)`                          Converts a number to an integer by
                                      removing its decimal part

  `range(1, limit + 1)`               Generates values from 1 through
                                      `limit`

  `n % i`                             Gives the remainder after dividing
                                      `n` by `i`

  `n // i`                            Gives the integer quotient

  `arr.append(x)`                     Adds `x` to the list

  `arr.sort()`                        Sorts the list in ascending order
  -----------------------------------------------------------------------

------------------------------------------------------------------------

## 7. Common Mistakes

1.  **Forgetting to import `math`**

    If you use `math.sqrt(n)`, write `import math` at the top. Otherwise
    Python raises `NameError: name 'math' is not defined`.

2.  **Forgetting `+ 1` in `range`**

    Python's `range` excludes its ending value. `+ 1` includes the
    integer square-root boundary.

3.  **Adding the square-root divisor twice**

    Use `if n // i != i:` so a perfect-square root is added only once.

4.  **Forgetting to sort**

    Paired divisors are not necessarily discovered in sorted order. Use
    `arr.sort()` before returning.

------------------------------------------------------------------------

## 8. Complexity Analysis

Let `k` be the number of divisors of `n`.

-   **Loop:** `O(√n)` checks.
-   **Sorting:** `O(k log k)`.
-   **Total time:** `O(√n + k log k)`.
-   **Space:** `O(k)` for storing the divisors.

This is faster than checking every integer from 1 to `n`, which takes
`O(n)` loop iterations.

------------------------------------------------------------------------

## 9. Quick Revision --- Remember This Flow

1.  Import `math`.
2.  Create an empty list `arr`.
3.  Loop from 1 to `√n`.
4.  Check `n % i == 0`.
5.  Add `i` because it is a divisor.
6.  Calculate its pair using `n // i`.
7.  Add the pair only if it is different from `i`.
8.  Sort the list.
9.  Return the list.

### Core Logic to Remember

``` python
if n % i == 0:
    arr.append(i)

    if n // i != i:
        arr.append(n // i)

arr.sort()
```

**Key idea:** Divisors come in pairs. Check only up to the square root,
and use `n // i` to find the paired divisor.
