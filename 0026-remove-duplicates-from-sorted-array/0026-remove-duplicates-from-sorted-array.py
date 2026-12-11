class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        numSet = set()
        i = 0
        for num in nums:
            if num not in numSet:
                nums[i] = num
                i += 1
                numSet.add(num)
        return i