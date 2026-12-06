class Solution:
    def replaceElements(self, arr: list[int]) -> list[int]:
        rightMaxArr = [0] * len(arr)
        rightMaxArr[-1] = -1
        maxSoFar = -1
        for i in range(len(rightMaxArr) - 1, 0, -1):
            maxSoFar = max(maxSoFar, arr[i])
            rightMaxArr[i - 1] = maxSoFar
        return rightMaxArr

