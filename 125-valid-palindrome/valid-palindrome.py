class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaned=''
        for ch in s:
            if ch.isalnum():
                cleaned+=ch.lower()
        
        reversed=cleaned[::-1]

        if reversed == cleaned:
            return True
        else:
            return False
        