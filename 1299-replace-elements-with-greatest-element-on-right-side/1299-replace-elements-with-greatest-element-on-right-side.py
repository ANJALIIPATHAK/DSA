class Solution:
    def replaceElements(self, arr: list[int]) -> list[int]:
        rightMaxArr = [0] * len(arr)
        rightMaxArr[-1] = -1
        rightMaxSoFar = -1
        for i in range(len(arr) - 1, 0, -1):
            rightMaxSoFar = max(rightMaxSoFar, arr[i])
            rightMaxArr[i - 1] = rightMaxSoFar
        return rightMaxArr
