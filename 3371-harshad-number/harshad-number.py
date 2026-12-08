class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:

        s = str(x)          # Convert the number into a string
                            # Example: 18 becomes "18"

        orgnl_num = x       # Store the original number
                            # We need it later for the divisibility check

        sum = 0             # Initialize sum to store the total of all digits

        # Loop through each digit of the string
        for i in s:

            dig = int(i)    # Convert the current character into an integer
                            # Example: '1' becomes 1

            sum += dig      # Add the current digit to the total sum

        # Check whether the original number is divisible by the sum of its digits
        if orgnl_num % sum == 0:

            return sum      # If divisible, return the sum of digits

        else:

            return -1       # If not divisible, return -1