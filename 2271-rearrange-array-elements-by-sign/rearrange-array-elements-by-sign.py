class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:

        # Initialize index 0 for positive numbers
        pos_index = 0

        # Initialize index 1 for negative numbers
        neg_index = 1

        # Create a new array of the same length
        # Initially, all positions contain 0
        ans = [0] * len(nums)

        # Traverse every element of the original array
        for num in nums:

            # Check whether the current number is positive
            if num > 0:

                # Place the positive number at the next even index
                ans[pos_index] = num

                # Move to the next even index (0, 2, 4, 6...)
                pos_index = pos_index + 2

            # If the number is negative
            else:

                # Place the negative number at the next odd index
                ans[neg_index] = num

                # Move to the next odd index (1, 3, 5, 7...)
                neg_index = neg_index + 2

        # Return the rearranged array
        return ans