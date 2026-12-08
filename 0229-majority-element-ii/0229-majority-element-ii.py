class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        numMap = {}
        n = len(nums)
        res = []
        for num in nums:
            numMap[num] = 1 + numMap.get(num, 0)
            if numMap[num] == (n // 3) + 1:
                res.append(num)
        return res

