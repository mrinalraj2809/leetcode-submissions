class Solution:
    def reverseBits(self, n: int) -> int:
        reversed_int = ""
        count_bits = 0
        while n:
            unit = n & 1
            reversed_int += str(unit)
            count_bits += 1
            n >>=1
        padd_zero = ["0"]*(32-count_bits)
        reversed_int = reversed_int + ''.join(padd_zero)
        return int(reversed_int, 2)