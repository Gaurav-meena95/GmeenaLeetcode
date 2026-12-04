class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums) 
        gola_index = -1
        for i in range(n-1,0,-1):
            if nums[i] > nums[i - 1]:
                gola_index = i - 1
                break
        if gola_index != -1:
            swap_indx = gola_index
            for j in range(n-1,gola_index,-1):
                if nums[j] > nums[gola_index]:
                    swap_indx = j
                    break
            curr = nums[swap_indx]
            nums[swap_indx] = nums[gola_index]
            nums[gola_index] = curr
            # nums[gola_index], nums[swap_indx] = nums[swap_indx], nums[gola_index]
        l = gola_index  + 1
        r = n-1
        while  l < r:
            curr = nums[l]
            nums[l] = nums[r]
            nums[r] = curr
            # nums[l], nums[r] = nums[r], nums[l]
            l += 1
            r -= 1
        return nums