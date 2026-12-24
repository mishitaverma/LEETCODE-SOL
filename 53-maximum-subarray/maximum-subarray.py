class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        current_sum = nums[0]
        best = nums[0]
        for i in range(1,len(nums)):
            current_sum = max(nums[i], current_sum + nums[i])
            best = max(best, current_sum)
        return best