class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def merge(arr, L, M, R):
            leftArr = arr[L : M + 1]
            rightArr = arr[M + 1 : R + 1]
            i = L
            j = 0
            k = 0

            while j < len(leftArr) and k < len(rightArr):
                if leftArr[j] <= rightArr[k]:
                    arr[i] = leftArr[j]
                    j += 1
                else:
                    arr[i] = rightArr[k]
                    k += 1
                i += 1
            
            while j < len(leftArr):
                arr[i] = leftArr[j]
                j += 1
                i += 1
            
            while k < len(rightArr):
                arr[i] = rightArr[k]
                k += 1
                i += 1
            return arr


        def mergeSort(arr, l, r):
            if l == r:
                return arr
            m = (l + r) // 2
            mergeSort(arr, l, m)
            mergeSort(arr, m + 1, r)
            merge(arr, l, m, r)
            return arr
        
        return mergeSort(nums, 0, len(nums) - 1)