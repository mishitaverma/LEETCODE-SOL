class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left = 0
        windowsum = 0
        minlen = float('inf')
        for right in range(len(nums)):
            windowsum += nums[right]
            while windowsum >= target:
                minlen = min(minlen,right-left+1)
                windowsum -= nums[left]
                left += 1
        if minlen == float('inf'):
            return 0
        else:
            return minlen