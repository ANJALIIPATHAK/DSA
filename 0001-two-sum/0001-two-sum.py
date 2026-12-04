class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numMap = {}
        for i in range(0, len(nums)):
            numMap[nums[i]] = i
        
        for i in range(0, len(nums)):
            difference = target - nums[i]
            if difference in numMap and numMap[difference] != i:
                return [i, numMap[difference]]