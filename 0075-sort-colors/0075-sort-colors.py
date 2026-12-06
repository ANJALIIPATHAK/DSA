class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        zeroBoundary = 0
        twoBoundary = len(nums) - 1
        i = 0

        while i <= twoBoundary:
            if nums[i] == 0:
                nums[i], nums[zeroBoundary] = nums[zeroBoundary], nums[i]
                zeroBoundary += 1
                i += 1
            elif nums[i] == 2:
                nums[i], nums[twoBoundary] = nums[twoBoundary], nums[i]
                twoBoundary -= 1
            else:
                i += 1
        