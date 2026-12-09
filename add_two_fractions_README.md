# Add Two Fractions --- README

## 1. Problem Statement

You are given two fractions as strings, such as `"5/2"` and `"1/2"`. Add
them and return the result in its simplest form as a string:
`"numerator/denominator"`.

Examples: - `"3/4" + "1/7"` → `"25/28"` - `"5/2" + "1/2"` → `"3/1"` -
`"1/3" + "1/6"` → `"1/2"`

## 2. Formula

For:

\[ `\frac{a}{b}`{=tex}+`\frac{c}{d}`{=tex} \]

Use cross multiplication:

\[ `\text{Numerator}`{=tex}=(a`\times `{=tex}d)+(c`\times `{=tex}b) \]

\[ `\text{Denominator}`{=tex}=b`\times `{=tex}d \]

Then simplify by dividing both values by their GCD (Greatest Common
Divisor).

## 3. Complete Python Code with Comments

``` python
class Solution:
    def addFractions(self, frac1: str, frac2: str) -> str:

        # Step 1: Split the first fraction using "/"
        # Example: "5/2" becomes ["5", "2"]
        # map(int, ...) converts both strings into integers
        num1, den1 = map(int, frac1.split("/"))

        # Step 2: Split the second fraction
        num2, den2 = map(int, frac2.split("/"))

        # Step 3: Add the fractions using cross multiplication
        numerator = (num1 * den2) + (num2 * den1)

        # Step 4: Multiply the denominators
        denominator = den1 * den2

        # Step 5: Copy values into temporary variables for GCD
        a = numerator
        b = denominator

        # Step 6: Find GCD using the Euclidean Algorithm
        while b != 0:
            # New a = old b; new b = old a % old b
            a, b = b, a % b

        # When b becomes 0, a contains the GCD
        gcd = a

        # Step 7: Simplify the fraction
        numerator = numerator // gcd
        denominator = denominator // gcd

        # Step 8: Return a STRING in the required "x/y" format
        return str(numerator) + "/" + str(denominator)
```

## 4. Understand the Python Statements

### `frac1.split("/")`

`split("/")` breaks the string wherever it finds `/`.

``` python
frac1 = "5/2"
print(frac1.split("/"))
```

Output:

``` text
['5', '2']
```

These are strings, so we convert them to integers.

### `map(int, ...)`

``` python
num1, den1 = map(int, frac1.split("/"))
```

This converts `"5"` to `5` and `"2"` to `2`, then assigns them to `num1`
and `den1`.

### Cross multiplication

For `5/2 + 1/2`:

``` text
numerator   = (5 * 2) + (1 * 2)
            = 10 + 2
            = 12

denominator = 2 * 2
            = 4
```

The fraction is now `12/4`.

## 5. Dry Run: `"5/2" + "1/2"`

### Step A --- Extract values

  Variable     Value
  ---------- -------
  `num1`           5
  `den1`           2
  `num2`           1
  `den2`           2

### Step B --- Calculate the new fraction

-   `numerator = (5 * 2) + (1 * 2) = 12`
-   `denominator = 2 * 2 = 4`

So we have `12/4`.

### Step C --- Find GCD of 12 and 4

  Iteration     `a` before   `b` before   `a % b`   New `a`   New `b`
  ----------- ------------ ------------ --------- --------- ---------
  1                     12            4         0         4         0

Now `b == 0`, so the loop stops. Therefore, `gcd = 4`.

### Step D --- Simplify

-   `numerator = 12 // 4 = 3`
-   `denominator = 4 // 4 = 1`

Final answer: `"3/1"`.

## 6. Why Do We Use GCD?

A fraction is in its simplest form when the numerator and denominator
have no common divisor other than 1.

For example, `12/4` can be simplified by dividing both values by 4:

`12/4 = 3/1`

## 7. Common Mistakes

### Mistake 1: Returning a list instead of a string

Incorrect:

``` python
return [numerator, denominator]
```

Correct:

``` python
return str(numerator) + "/" + str(denominator)
```

The problem asks for a string like `"3/1"`, not a list like `[3, 1]`.

### Mistake 2: Not simplifying

Returning `"12/4"` is mathematically equal to 3, but it is not in
simplest fraction form. Use GCD to simplify.

### Mistake 3: Using `/` instead of `//`

Use `//` for integer division so the numerator and denominator remain
integers.

## 8. Complexity

-   **GCD time complexity:** `O(log N)`, where N is the larger of the
    calculated numerator and denominator.
-   **Auxiliary space:** `O(1)` extra variables, excluding input and
    output strings.
-   The string splitting and integer conversion also take time
    proportional to the input length.

## 9. Quick Revision --- Remember This Flow

1.  Split both fraction strings using `/`.
2.  Convert the parts to integers using `map(int, ...)`.
3.  Calculate the numerator using cross multiplication.
4.  Multiply the denominators.
5.  Find GCD using the Euclidean Algorithm.
6.  Divide numerator and denominator by GCD.
7.  Convert both values to strings and join them with `/`.
8.  Return the final string.

### Core Pattern

``` python
numerator = (num1 * den2) + (num2 * den1)
denominator = den1 * den2

a, b = numerator, denominator
while b != 0:
    a, b = b, a % b

gcd = a
numerator //= gcd
denominator //= gcd

return str(numerator) + "/" + str(denominator)
```
