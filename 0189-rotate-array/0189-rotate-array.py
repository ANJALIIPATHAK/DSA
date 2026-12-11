class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        n = len(nums)
        k = k % n
        pivot = n - k
        nums[ : ] = nums[pivot : ] + nums[ : pivot]