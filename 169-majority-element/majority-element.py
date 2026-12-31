class Solution:
    def majorityElement(self, nums: list[int]) -> int:

        # Step 1: Initialize count and candidate element.
        # count represents the remaining votes of the candidate.
        count = 0
        el = None

        # Step 2: Traverse the complete array.
        for i in range(len(nums)):

            # If count becomes 0, select the current element
            # as a new majority candidate.
            if count == 0:
                count = 1
                el = nums[i]

            # If the current element is equal to the candidate,
            # increase its vote count by 1.
            elif nums[i] == el:
                count = count + 1

            # If the current element is different from the candidate,
            # cancel one vote by decreasing the count.
            else:
                count = count - 1

        # Step 3: Verify the candidate.
        # Count how many times the candidate actually appears.
        count1 = 0

        for num in nums:

            # If the current number matches the candidate,
            # increase its actual frequency.
            if num == el:
                count1 = count1 + 1

        # Step 4: Majority element must appear more than n/2 times.
        if count1 > len(nums) // 2:
            return el

        # If no majority element exists, return -1.
        return -1