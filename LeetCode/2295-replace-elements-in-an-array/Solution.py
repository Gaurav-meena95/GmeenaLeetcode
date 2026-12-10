class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        n = len(nums)
        d = {}
        for i in range(n):
            d[nums[i]] = i
        print(d)
        for key,val in operations:
            if key in d:
                idx = d[key]
                nums[d[key]] = val
                d[val] = idx
        return nums