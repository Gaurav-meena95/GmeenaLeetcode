class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        maxi = max(candies)
        ans = []
        for i in candies:
            if i + extraCandies >= maxi:
                ans.append(True)
            else:
                ans.append(False)
        return ans