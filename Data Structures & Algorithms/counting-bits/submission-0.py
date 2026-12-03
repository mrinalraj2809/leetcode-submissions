class Solution:
    def count1(self, n):
        count = 0
        while n:
            if n & 1 == 1:
                count += 1
            n >>= 1
        return count
    def countBits(self, n: int) -> List[int]:
        res = []
        while n>-1:
            val = self.count1(n)
            res.insert(0, val)
            n -= 1
        return res