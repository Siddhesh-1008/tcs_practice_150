class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:

        # Example:
        # nums = [1, 0, -1, 0, -2, 2]
        # target = 0

        # Step 1: Sort the array.
        # Sorting helps us use two pointers and skip duplicates.
        nums.sort()

        # Store all unique quadruplets.
        ans = []

        # Length of the array.
        n = len(nums)

        # Step 2: First loop fixes the first element.
        for i in range(n):

            # Skip duplicate first elements.
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            # Step 3: Second loop fixes the second element.
            for j in range(i + 1, n):

                # Skip duplicate second elements.
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue

                # Step 4: Initialize two pointers.
                # k starts after j.
                # l starts from the last index.
                k = j + 1
                l = n - 1

                # Step 5: Find the remaining two elements.
                while k < l:

                    # Calculate the sum of all four elements.
                    total = nums[i] + nums[j] + nums[k] + nums[l]

                    # If sum is smaller than target,
                    # move k right to increase the sum.
                    if total < target:
                        k += 1

                    # If sum is greater than target,
                    # move l left to decrease the sum.
                    elif total > target:
                        l -= 1

                    # If sum equals target, we found a quadruplet.
                    else:

                        # Store the valid quadruplet.
                        ans.append([
                            nums[i],
                            nums[j],
                            nums[k],
                            nums[l]
                        ])

                        # Move both pointers to search for another pair.
                        k += 1
                        l -= 1

                        # Skip duplicate values at k.
                        while k < l and nums[k] == nums[k - 1]:
                            k += 1

                        # Skip duplicate values at l.
                        while k < l and nums[l] == nums[l + 1]:
                            l -= 1

        # Return all unique quadruplets.
        return ans