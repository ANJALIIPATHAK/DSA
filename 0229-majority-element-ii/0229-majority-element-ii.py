class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        numMap = {}
        resSet = set()
        n = len(nums)

        for num in nums:
            numMap[num] = 1 + numMap.get(num, 0)
            if numMap[num] > n / 3:
                resSet.add(num)
        return list(resSet)