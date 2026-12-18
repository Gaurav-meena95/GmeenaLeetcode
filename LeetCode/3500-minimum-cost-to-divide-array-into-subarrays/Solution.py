class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        prefix_nums = [0] * (n + 1)
        prefix_cost = [0] * (n + 1)
        for idx in range(n):
            prefix_nums[idx + 1] = prefix_nums[idx] + nums[idx]
            prefix_cost[idx + 1] = prefix_cost[idx] + cost[idx]

        total_cost = prefix_cost[n]
        INF = float('inf')
        memo = {}

        def fn(l):
            if l == n:
                return 0
            if l in memo:
                return memo[l]

            best = INF
            suffix_penalty = k * (total_cost - prefix_cost[l])
            for r in range(l, n):
                sub_cost_sum = prefix_cost[r + 1] - prefix_cost[l]
                curr_sub_cost = prefix_nums[r + 1] * sub_cost_sum + suffix_penalty
                best = min(best, curr_sub_cost + fn(r + 1))

            memo[l] = best
            return best

        return fn(0)