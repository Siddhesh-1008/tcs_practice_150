class Solution:
    def rotate(self, nums: list[int], k: int) -> None:

        # Step 1: Find the length of the array
        nums_length = len(nums)

        # Step 2: If k is greater than array length,
        # use remainder to get the effective rotations.
        # Example: 7 % 5 = 2
        k = k % nums_length

        # Step 3: Reverse the complete array
        # [1, 2, 3, 4, 5, 6, 7]
        # becomes [7, 6, 5, 4, 3, 2, 1]
        nums.reverse()

        # Step 4: Reverse the first k elements
        # [7, 6, 5] becomes [5, 6, 7]
        nums[:k] = nums[:k][::-1]

        # Step 5: Reverse the remaining elements
        # [4, 3, 2, 1] becomes [1, 2, 3, 4]
        nums[k:] = nums[k:][::-1]

        # Final array: [5, 6, 7, 1, 2, 3, 4]