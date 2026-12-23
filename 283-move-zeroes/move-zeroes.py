class Solution:
    def moveZeroes(self, arr: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        j=-1
        for i in range(0,len(arr)):
            if arr[i] == 0:
                j=i
                break
        
        if j == -1:
            return
        
        for i in range(j+1,len(arr)):
            if arr[i]!=arr[j]:
                arr[i],arr[j]=arr[j],arr[i]
                j=j+1
        
        return arr
        