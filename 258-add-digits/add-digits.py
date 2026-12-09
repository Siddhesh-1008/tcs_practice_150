class Solution:
    def addDigits(self, num: int) -> int:

        # Repeat until the number becomes a single digit
        while num >= 10:

            total = 0  # Store the sum of digits

            # Convert number into string and visit each digit
            for i in str(num):

                dig = int(i)  # Convert character into integer
                total += dig  # Add digit to total

            num = total  # Update num with the sum of digits

        return num  # Return the final single digit
