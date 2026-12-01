class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        if n < 3:
            return []
        nums.sort()
        ans = []
        def fn(l,r,target):
            found = []
            while l < r:
                s = nums[l] + nums[r]
                if s == target:
                    found.append([-target, nums[l], nums[r]])
                    while l < r and nums[l] == nums[l + 1]:
                        l += 1
                    while l < r and nums[r] == nums[r - 1]:
                        r -= 1
                    l += 1
                    r -= 1
                elif s < target:
                    l += 1
                else:
                    r -= 1
            return found
        for i in range(n-2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            l = i + 1
            r = n - 1
            target = -(nums[i])
            sub = fn(l,r,target)
            if sub:
                for i in sub:
                    ans.append(i)
        return ans