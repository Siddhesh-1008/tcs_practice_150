# Swap Two Numbers

## Problem
Given two numbers `a` and `b`, exchange their values.

## Method 1: Using a Temporary Variable (beginner-friendly)

```python
class Solution:
    def get(self, a, b):
        # Save the value of a before changing it.
        temp = a

        # Put the old value of b into a.
        a = b

        # Put the saved old value of a into b.
        b = temp

        # Return the numbers in swapped order.
        return a, b
```

### Dry Run

Input: `a = 10`, `b = 20`

| Step | a | b | temp |
|---|---:|---:|---:|
| Initial values | 10 | 20 | — |
| `temp = a` | 10 | 20 | 10 |
| `a = b` | 20 | 20 | 10 |
| `b = temp` | 20 | 10 | 10 |

**Output:** `(20, 10)`

## Method 2: Python Tuple Swap

Python also allows swapping directly:

```python
a, b = b, a
```

Python evaluates the right-hand side first, then assigns the values to the left-hand side.

## Method 3: Using XOR (Bit Manipulation)

```python
class Solution:
    def get(self, a, b):
        # XOR combines the bit patterns of a and b.
        a = a ^ b

        # Recover the original value of a into b.
        b = a ^ b

        # Recover the original value of b into a.
        a = a ^ b

        # Return the swapped values.
        return a, b
```

### XOR Dry Run

Input: `a = 5` (`0101`), `b = 3` (`0011`)

| Step | Operation | a | b |
|---|---|---|---|
| Initial | — | `0101` | `0011` |
| 1 | `a = a ^ b` | `0110` | `0011` |
| 2 | `b = a ^ b` | `0110` | `0101` |
| 3 | `a = a ^ b` | `0011` | `0101` |

**Output:** `(3, 5)`

> In normal Python code, prefer `a, b = b, a` or the temporary-variable method. XOR swapping is mainly useful for understanding bitwise operations.

## Complexity

For all three methods:
- Time: `O(1)`.
- Extra space: `O(1)` (the temporary-variable method uses one extra variable).
