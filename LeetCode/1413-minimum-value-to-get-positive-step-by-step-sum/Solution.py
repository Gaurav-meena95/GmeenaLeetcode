class Solution:
    def minStartValue(self, nums: list[int]) -> int:
        curr = 0
        mini = 0
        for i in nums:
            curr += i
            mini = min(curr,mini)
        return max(1,1-mini)