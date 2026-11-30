class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        ans = []
        curr = []
        nums.sort()
        def fn(idx):
            ans.append(curr[:])
            for i in range(idx,n):
                if i > idx and nums[i] == nums[i -1 ]:
                    continue
                curr.append(nums[i])
                fn(i + 1)
                curr.pop()
        fn(0)
        return ans