class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        majorityElem = nums[0]
        count = 0

        for num in nums:
            if count == 0:
                majorityElem = num
            if num == majorityElem:
                count += 1
            else:
                count -= 1
        return majorityElem
                