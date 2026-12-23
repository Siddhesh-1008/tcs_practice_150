class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        # # Total number of elements
        # n = len(nums)

        # # Calculate expected sum from 0 to n
        # expected_sum = n * (n + 1) // 2

        # # Calculate actual sum of array
        # actual_sum = 0
        # for num in nums:
        #     actual_sum += num

        # # Difference gives the missing number
        # return expected_sum - actual_sum

        #XOR
        # Step 1: Array ki length find karo.
        # Yahan nums = [3, 0, 1], isliye n = 3.
        # Matlab humein 0 se 3 tak numbers check karne hain.
        n = len(nums)

        # Step 2: ans ko 0 se initialize kiya.
        # XOR operation mein 0 se start kar sakte hain.
        ans = 0

        # Step 3: 0 se n tak saare numbers par loop chalao.
        # range(n + 1) ka matlab range(4) = 0, 1, 2, 3.
        for i in range(n + 1):

            # Har expected number ko ans ke saath XOR karo.
            # XOR ka rule: same number ^ same number = 0.
            # Example: 1 ^ 1 = 0.
            ans = ans ^ i

        # Step 4: Ab original array ke numbers par loop chalao.
        for num in nums:

            # Array ke har number ko bhi ans ke saath XOR karo.
            # Jo numbers expected aur actual dono mein hain,
            # woh apne aap cancel ho jayenge.
            ans = ans ^ num

        # Step 5: Common numbers cancel ho gaye.
        # Sirf missing number bachega.
        return ans

        