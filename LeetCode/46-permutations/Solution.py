class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        ans = []
        curr = []
        def fn(curr):
            if len(nums) == len(curr):
                ans.append(curr[:])
                return
            for k in nums:
                if k not in curr:
                    curr.append(k)
                    fn(curr)
                    curr.pop()

        fn(curr)
        return ans