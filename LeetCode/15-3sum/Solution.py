class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        n = len(nums)
        def fn(l,r,target):
            found = []
            while l < r:
                s = nums[l] + nums[r]
                if s == target:
                    found.append([-target,nums[l],nums[r]])
                    while l < r and nums[l] == nums[ l + 1]: #help to skip dupplicate
                        l += 1
                    while l < r and nums[r] == nums[ r -  1]: #help to skip dupplicate
                        r -= 1
                    l += 1
                    r -= 1
                elif s < target:
                    l += 1
                else:
                    r -= 1
            return found
        if n < 3:
            return []
        ans = []
        for i in range(n):
            if i > 0 and nums[i] == nums[i - 1]: # already found
                continue
            #a + b + c = 0     so  a + b = -c
            target = -(nums[i])
            l = i + 1
            r = n - 1
            sub =  fn(l,r,target)
            if sub:
                for i in sub:
                    ans.append(i)
        return ans