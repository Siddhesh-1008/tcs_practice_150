class Solution:
    def addDigits(self, num: int) -> int:

        while num>=10:
            total=0
            for i in str(num):
                dig=int(i)
                total+=dig
            
            num=total
        return num
        