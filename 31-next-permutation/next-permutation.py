class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Modify nums in-place to get the next lexicographically
        greater permutation. Do not return the array.
        """

        n = len(nums)

        # Initially, assume that no breakpoint exists.
        index = -1

        # STEP 1: FIND THE BREAKPOINT
        # Traverse the array from right to left.
        #
        # Example:
        # nums = [1, 3, 2]
        #
        # Check nums[1] < nums[2] -> 3 < 2 -> False
        # Check nums[0] < nums[1] -> 1 < 3 -> True
        #
        # Therefore, index = 0 (breakpoint value = 1).

        for i in range(n - 2, -1, -1):
            if nums[i] < nums[i + 1]:
                index = i
                break

        # STEP 2: CHECK IF BREAKPOINT EXISTS
        #
        # If index is still -1, it means the entire array
        # is in descending order.
        #
        # Example:
        # nums = [3, 2, 1]
        #
        # This is already the largest possible permutation.
        # So reverse it to get the smallest permutation:
        # [3, 2, 1] -> [1, 2, 3]

        if index == -1:
            nums.reverse()
            return

        # STEP 3: FIND THE NEXT GREATER ELEMENT
        #
        # Start searching from the rightmost element.
        # Find the first element greater than nums[index].
        #
        # Example:
        # nums = [1, 3, 2]
        # index = 0, nums[index] = 1
        #
        # Check nums[2] = 2 > 1 -> True
        # So we swap 1 and 2.

        for i in range(n - 1, index, -1):
            if nums[i] > nums[index]:

                # Swap breakpoint with the next greater element.
                # [1, 3, 2] -> [2, 3, 1]
                nums[index], nums[i] = nums[i], nums[index]
                break

        # STEP 4: REVERSE THE RIGHT PART (SUFFIX)
        #
        # Reverse all elements after the breakpoint.
        #
        # Before reversing:
        # [2, 3, 1]
        #
        # Suffix = [3, 1]
        #
        # After reversing:
        # [2, 1, 3]
        #
        # This gives us the smallest possible suffix,
        # resulting in the immediate next permutation.

        nums[index + 1:] = reversed(nums[index + 1:])

        # No return statement is needed.
        # The original nums list has been modified in-place.
