class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        rightPrefixArr = [1] * len(nums)
        rightPrefix = 1
        for i in range(1, len(nums)):
            rightPrefix *= nums[i - 1]
            rightPrefixArr[i] = rightPrefix

        leftPrefixArr = [1] * len(nums)
        leftPrefix = 1
        for i in range(len(nums) - 2, -1, -1):
            leftPrefix *= nums[i + 1]
            leftPrefixArr[i] = leftPrefix

        res = []
        for i in range(0, len(nums)):
            res.append(rightPrefixArr[i] * leftPrefixArr[i])
        return res