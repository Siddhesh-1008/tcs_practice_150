
class Solution:
    def removeDuplicates(self, nums):

        # If array contains only one element,
        # that element is already unique.
        if len(nums) == 1:
            return 1

        # i points to the last unique element.
        # Initially, first element is unique.
        i = 0

        # j traverses the array starting from index 1.
        for j in range(1, len(nums)):

            # Check whether current element is different
            # from the last unique element.
            if nums[j] != nums[i]:

                # Move i to the next unique position.
                i += 1

                # Copy the new unique element to position i.
                nums[i] = nums[j]

        # Number of unique elements is i + 1.
        return i + 1
