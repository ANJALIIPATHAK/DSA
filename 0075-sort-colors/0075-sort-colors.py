class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        countArr = [0] * 3
        for num in nums:
            countArr[num] += 1

        index = 0
        for i in range(3):
            while countArr[i]:
                nums[index] = i
                index += 1
                countArr[i] -= 1
