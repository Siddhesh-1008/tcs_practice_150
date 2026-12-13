class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        # count variable mein total number of 1s store karenge.
        # Initially count 0 hai.

        while n > 0:
            # Jab tak n zero nahi hota, loop execute hoga.

            rem = n % 2
            # n ko 2 se divide karne par remainder milega.
            # Binary representation mein remainder 0 ya 1 hota hai.

            if rem == 1:
                count += 1
                # Agar remainder 1 hai, toh ek set bit mil gaya.
                # Isliye count ko 1 se increase karenge.

            n = n // 2
            # n ko 2 se divide karke quotient update karenge.
            # Next iteration mein updated n check hoga.

        return count
        