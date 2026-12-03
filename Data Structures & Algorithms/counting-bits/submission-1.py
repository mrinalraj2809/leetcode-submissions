class Solution:
    def count1(self, dp, n):
        if dp[n] != 0 or n == 0:
            return dp[n]

        original_n = n
        count = 0

        while n:
            if n & 1:
                count += 1
            n >>= 1

        dp[original_n] = count
        return count

    def countBits(self, n: int) -> List[int]:
        dp = [0] * (n + 1)
        res = []

        for i in range(n + 1):
            res.append(self.count1(dp, i))

        return res