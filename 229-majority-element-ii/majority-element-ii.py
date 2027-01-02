class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:

        # Example:
        # nums = [1, 1, 1, 3, 3, 2, 2, 2]

        # Step 1: Initialize two possible majority candidates.
        el1 = None
        el2 = None

        # Initialize counters for both candidates.
        count1 = 0
        count2 = 0

        # Step 2: First traversal - find two possible candidates.
        for num in nums:

            # If first counter becomes zero and current number
            # is different from second candidate,
            # select current number as first candidate.
            if count1 == 0 and num != el2:
                count1 = 1
                el1 = num

            # If second counter becomes zero and current number
            # is different from first candidate,
            # select current number as second candidate.
            elif count2 == 0 and num != el1:
                count2 = 1
                el2 = num

            # If current number matches first candidate,
            # increase first candidate's vote count.
            elif num == el1:
                count1 += 1

            # If current number matches second candidate,
            # increase second candidate's vote count.
            elif num == el2:
                count2 += 1

            # If current number matches neither candidate,
            # cancel one vote from both candidates.
            else:
                count1 -= 1
                count2 -= 1

        # Step 3: Reset counters to calculate actual frequencies.
        # First-pass counters are vote balances, not actual frequencies.
        count1 = 0
        count2 = 0

        # Step 4: Second traversal - verify both candidates.
        for num in nums:

            # Count actual occurrences of first candidate.
            if num == el1:
                count1 += 1

            # Count actual occurrences of second candidate.
            if num == el2:
                count2 += 1

        # Step 5: Calculate minimum required frequency.
        n = len(nums)

        # Element must appear MORE than n/3 times.
        mini = (n // 3) + 1

        # Step 6: Store valid majority elements.
        ans = []

        # Check whether first candidate satisfies the condition.
        if count1 >= mini:
            ans.append(el1)

        # Check whether second candidate satisfies the condition.
        if count2 >= mini:
            ans.append(el2)

        # Step 7: Sort majority elements in ascending order.
        ans.sort()

        # Return the final answer.
        return ans
