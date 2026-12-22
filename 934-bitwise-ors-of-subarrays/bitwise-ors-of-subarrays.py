
class Solution:
    def subarrayBitwiseORs(self, arr):

        # # Example: arr = [1, 2, 4]

        # # Set stores only unique OR results.
        # # Initially result = set()
        # result = set()

        # # i represents the starting index of a subarray.
        # # For [1, 2, 4], i will be 0, 1, 2.
        # for i in range(len(arr)):

        #     # Start OR calculation from 0 for every new subarray.
        #     # Example: when i = 0, ans = 0.
        #     ans = 0

        #     # j represents the ending index of the subarray.
        #     # It starts from i so that subarray is continuous.
        #     for j in range(i, len(arr)):

        #         # Perform bitwise OR with the current element.
        #         # Example:
        #         # i = 0, j = 0: ans = 0 | 1 = 1
        #         # i = 0, j = 1: ans = 1 | 2 = 3
        #         # i = 0, j = 2: ans = 3 | 4 = 7
        #         ans = ans | arr[j]

        #         # Add the OR answer to the set.
        #         # Example: result becomes {1}, then {1, 3},
        #         # then {1, 3, 7}.
        #         # Duplicate values are automatically ignored.
        #         result.add(ans)

        # # Count the unique OR results.
        # # Example: {1, 2, 3, 4, 6, 7} has 6 values.
        # return len(result)

        #--------------------------------------------------------------------------------#
        # Example: arr = [1, 2, 4]

        # Stores OR answers of subarrays ending at previous index.
        # Initially: current = {}
        current = set()

        # Stores all unique OR answers.
        # Initially: result = {}
        result = set()

        # Pick each number one by one.
        for num in arr:

            # Create an empty set for current number.
            new_set = set()

            # Start a new subarray containing only num.
            # Example: First num = 1
            # Subarray = [1], OR = 1
            # new_set = {1}
            new_set.add(num)

            # Extend all previous subarrays by adding num.
            for value in current:

                # Example: When num = 2 and value = 1:
                # Previous subarray = [1]
                # New subarray = [1, 2]
                # OR = 1 | 2 = 3
                new_set.add(value | num)

            # Replace old current with new results.
            # Example: After processing num = 2:
            # current = {2, 3}
            current = new_set

            # Save all current answers in the final result.
            # Duplicate answers are automatically ignored.
            result.update(current)

        # Count all unique OR answers.
        return len(result)


            
