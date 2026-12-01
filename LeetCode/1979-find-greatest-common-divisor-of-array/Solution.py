class Solution:
    def findGCD(self, nums: list[int]) -> int:
        def fn(a,b):
            while b != 0:
                a , b = b,a % b
            return a
        return fn(max(nums),min(nums))