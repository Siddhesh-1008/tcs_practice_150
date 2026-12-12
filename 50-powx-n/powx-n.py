class Solution:
    def myPow(self, x: float, n: int) -> float:

        # Store the original exponent because n will change inside the loop
        m = n

        # If exponent is negative, convert it into positive
        # Example: -3 becomes 3
        if n < 0:
            n = -n

        # Initially answer is 1.0
        # Because any number raised to power 0 is 1
        ans = 1.0

        # Continue the loop until exponent becomes 0
        while n > 0:

            # Check whether exponent is ODD
            # If remainder is 1, exponent is odd
            if n % 2 == 1:

                # Multiply current answer with the base
                ans = ans * x

                # Reduce exponent by 1
                # Example: 5 becomes 4
                n = n - 1

            # If exponent is EVEN
            else:

                # Divide exponent by 2
                # Example: 4 becomes 2
                n = n // 2

                # Square the base
                # Example: 2 becomes 4, 4 becomes 16
                x = x * x

        # If original exponent was negative,
        # return reciprocal of the calculated answer
        # Example: 2^-2 = 1 / 4 = 0.25
        if m < 0:
            return 1.0 / ans

        # Return final answer for positive exponent
        return ans