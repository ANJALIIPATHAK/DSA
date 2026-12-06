class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0
        i = 0
        for num in nums:
            if num != val:
                nums[i] = num
                i += 1
                k += 1
        return k
