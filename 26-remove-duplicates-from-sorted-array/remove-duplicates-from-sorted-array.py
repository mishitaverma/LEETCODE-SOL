class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        leftHand = 0
        for rightHand in range(1,len(nums)):
            if nums[rightHand] != nums[leftHand]:
                leftHand +=1
                nums[leftHand] = nums[rightHand]
        return leftHand +1