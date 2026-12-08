class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        prefix = [0] * n
        prefix[0] = nums[0]
        for i in range(1,n):
            prefix[i] = prefix[i - 1] + nums[i]
        mini_diff = float('inf')
        ans = 0
        for i in range(n):
            left_avg = prefix[i] // (i +1)
            if n - i -1 > 0:
                right_avg = (prefix[-1] - prefix[i]) // (n - i -1)
            else:
                right_avg = 0
            diff = abs(left_avg - right_avg)
            if diff < mini_diff:
                mini_diff = diff
                ans = i
        return ans