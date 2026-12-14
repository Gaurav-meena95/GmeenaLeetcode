class Solution:
    def minStartValue(self, nums: list[int]) -> int:
        n = len(nums)
        # l = max(nums)
        # h = l * n
        for i in range(1,10**5):
            curr = i
            found = True
            for j in nums:
                curr += j
                if curr <=0:
                    found = False
                    break
            if found:
                return i