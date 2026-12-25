class Solution:
    def sortColors(self, nums: list[int]) -> None:
        # Initialize three counters to count 0s, 1s and 2s
        cnt0 = 0
        cnt1 = 0
        cnt2 = 0

        # STEP 1: Traverse the complete array to count occurrences
        for i in range(len(nums)):

            # If current element is 0, increase cnt0
            if nums[i] == 0:
                cnt0 += 1

            # If current element is 1, increase cnt1
            elif nums[i] == 1:
                cnt1 += 1

            # Otherwise, the element must be 2, so increase cnt2
            else:
                cnt2 += 1

        # STEP 2: Place all 0s at the beginning of the array
        # range(cnt0) means indices from 0 to cnt0-1
        for i in range(cnt0):
            nums[i] = 0

        # STEP 3: Place all 1s immediately after the 0s
        # Start from cnt0 and stop before cnt0 + cnt1
        for i in range(cnt0, cnt0 + cnt1):
            nums[i] = 1

        # STEP 4: Place all 2s after the 1s
        # Start after all 0s and 1s
        # Continue until the last index of the array
        for i in range(cnt0 + cnt1, len(nums)):
            nums[i] = 2

        # Return the sorted array
        return nums