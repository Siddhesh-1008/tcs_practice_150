class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:

        # Example:
        # nums = [100, 4, 200, 1, 3, 2]

        # Step 1: Find the size of the array.
        n = len(nums)

        # Step 2: If the array is empty, return 0.
        if n == 0:
            return 0

        # Step 3: Initialize longest sequence length.
        longest = 1

        # Step 4: Create an empty set.
        # Set stores only unique elements.
        st = set()

        # Step 5: Insert all array elements into the set.
        for i in range(n):
            st.add(nums[i])

        # Now:
        # st = {100, 4, 200, 1, 3, 2}

        # Step 6: Traverse every unique element in the set.
        for num in st:

            # Step 7: Check whether num-1 exists.
            # If it exists, num is NOT the starting number
            # of a consecutive sequence.
            if num - 1 not in st:

                # Step 8: We found the starting number.
                # Start counting the consecutive sequence.
                cnt = 1

                # Store the starting number in x.
                x = num

                # Example: If x = 1, check whether 2 exists.
                # Then check 3, 4, and so on.
                while x + 1 in st:

                    # Move to the next consecutive number.
                    x = x + 1

                    # Increase the sequence length.
                    cnt = cnt + 1

                # Step 9: Update the longest sequence found so far.
                longest = max(longest, cnt)

        # Step 10: Return the maximum consecutive sequence length.
        return longest