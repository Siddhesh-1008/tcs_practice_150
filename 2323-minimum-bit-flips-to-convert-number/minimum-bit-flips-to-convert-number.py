class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:

        ans = start ^ goal
        # XOR compares the binary bits of start and goal.
        # If two bits are different, XOR gives 1.
        # If two bits are same, XOR gives 0.
        # Therefore, ans contains 1 wherever a flip is required.

        count = 0
        # Stores the total number of bits that need to be flipped.

        while ans > 0:
            # Continue until all binary digits have been checked.

            rem = ans % 2
            # Get the last binary digit (0 or 1).

            if rem == 1:
                count += 1
                # If the digit is 1, one bit needs to be flipped.

            ans = ans // 2
            # Remove the last binary digit and check the next one.

        return count
        # Return the minimum number of required bit flips.