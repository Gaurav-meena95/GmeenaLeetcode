class Solution:
    def multiply(self,ans,size,mul):
        carry = 0
        for i in range(size):
            res = ans[i] * mul
            res = res + carry
            ans[i] = res % 10
            carry = res // 10
        while carry > 0:
            ans[size] = carry % 10
            size += 1
            carry = carry // 10
        return size

    def factorial(self, n):
        ans = [0] * 10000
        size = 1
        ans[0] = 1
        for mul in range(2,n + 1):
            size = self.multiply(ans,size,mul)
        
        result = []
        for i in range(size - 1,-1,-1):
            result.append(ans[i])
        return result
        