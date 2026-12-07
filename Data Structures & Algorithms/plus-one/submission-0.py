class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        carry = 1
        result = []
        for d in digits[::-1]:
            new_digit = (d + carry ) % 10
            carry = (d + carry ) // 10
            result.insert(0, new_digit)
        if carry:
            result.insert(0, carry)
        return result
