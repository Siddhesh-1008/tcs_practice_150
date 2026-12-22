class Solution:
    def singleNumber(self, nums: List[int]) -> int:

        # Initially answer 0 rakhenge
        ans = 0

        # Array ke har element par loop chalega
        for i in nums:

            # Current number ko ans ke saath XOR karenge
            ans = ans ^ i

        # Jo number sirf ek baar aaya hai wahi bachega
        return ans
        