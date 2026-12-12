class Solution:
    def distance(self, nums: List[int]) -> List[int]:
        n = len(nums)
        idxsum_l = {}
        idxcount_l = {}
        ans = [0] * n
        for i in range(n):
            x = nums[i]
            if x in idxcount_l:
                val = idxcount_l[x] * i - idxsum_l[x]
                idxcount_l[x] += 1
                idxsum_l[x] += i
                ans[i] += val
            else:
                idxcount_l[x] = 1
                idxsum_l[x]  = i
        idxsum_r = {}
        idxcount_r = {}
        for i in range(n-1,-1,-1):
            x = nums[i]
            if x in idxcount_r:
                val = idxsum_r[x] - idxcount_r[x] * i
                idxcount_r[x] += 1
                idxsum_r[x] += i
                ans[i] += val
            else:
                idxcount_r[x] = 1
                idxsum_r[x]  = i
        return ans