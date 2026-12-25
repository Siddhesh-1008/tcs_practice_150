class Solution:
    def merge(self, arr1: list[int], m: int, arr2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
         # left = pointer for arr1
        # right = pointer for arr2
        # left = 0
        # right = 0

        # # Temporary array to store merged sorted elements
        # arr3 = []

        # # Step 1: Compare elements of both arrays
        # # Continue until either array gets completely traversed
        # while left < m and right < n:

        #     # If arr1 element is smaller or equal,
        #     # add arr1 element to arr3
        #     if arr1[left] <= arr2[right]:
        #         arr3.append(arr1[left])
        #         left = left + 1  # Move arr1 pointer

        #     # Otherwise, add arr2 element to arr3
        #     else:
        #         arr3.append(arr2[right])
        #         right = right + 1  # Move arr2 pointer

        # # Step 2: If elements are remaining in arr1,
        # # copy all of them into arr3
        # while left < m:
        #     arr3.append(arr1[left])
        #     left = left + 1

        # # Step 3: If elements are remaining in arr2,
        # # copy all of them into arr3
        # while right < n:
        #     arr3.append(arr2[right])
        #     right = right + 1

        # # Step 4: Copy sorted elements from arr3 back to arr1
        # # arr1 has a total capacity of m+n
        # for i in range(m + n):
        #     arr1[i] = arr3[i]

        # # Return is optional; LeetCode 88 checks arr1 directly
        # return arr1


        # GAP METHOD
        # Total number of valid elements in both arrays
        length = m + n

        # Calculate initial gap using ceiling division
        # Example: length = 6, gap = 3
        gap = (length // 2) + (length % 2)

        # Continue until gap becomes 0
        while gap > 0:

            # Initialize two pointers
            left = 0
            right = left + gap

            # Compare elements while right is within total length
            while right < length:

                # CASE 1:
                # Both left and right pointers are in arr1
                if left < m and right < m:

                    # If left element is greater, swap them
                    if arr1[left] > arr1[right]:
                        arr1[left], arr1[right] = arr1[right], arr1[left]

                # CASE 2:
                # Left pointer is in arr1 and right pointer is in arr2
                elif left < m and right >= m:

                    # right-m converts the logical index into arr2 index
                    if arr1[left] > arr2[right - m]:
                        arr1[left], arr2[right - m] = (
                            arr2[right - m], arr1[left]
                        )

                # CASE 3:
                # Both left and right pointers are in arr2
                else:

                    # Convert both logical indices into arr2 indices
                    if arr2[left - m] > arr2[right - m]:
                        arr2[left - m], arr2[right - m] = (
                            arr2[right - m], arr2[left - m]
                        )

                # Move both pointers one position forward
                left = left + 1
                right = right + 1

            # If gap is 1, this was the final comparison pass
            if gap == 1:
                break

            # Reduce gap using ceiling division
            gap = (gap // 2) + (gap % 2)

        # After sorting the combined logical array,
        # copy sorted arr2 elements into the empty positions of arr1
        for i in range(n):
            arr1[m + i] = arr2[i]

        # LeetCode 88 checks arr1 directly; return is optional
        return arr1