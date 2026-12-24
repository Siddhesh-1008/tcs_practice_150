class Solution:
    def intersection(self, nums1, nums2):

        # Store common unique elements
        ans = []

        # Create visited array for nums2
        # Initially all positions are unused (0)
        vis = [0] * len(nums2)

        # Traverse first array
        for i in range(len(nums1)):

            # Traverse second array
            for j in range(len(nums2)):

                # Check three conditions:
                # 1. Both elements must be equal
                # 2. nums2[j] must not be used already
                # 3. Element must not already exist in ans
                if (nums1[i] == nums2[j]
                    and vis[j] == 0
                    and nums1[i] not in ans):

                    # Add common unique element
                    ans.append(nums1[i])

                    # Mark this position as visited
                    vis[j] = 1

                    # Stop searching for current nums1[i]
                    break

        # Return unique common elements
        return ans