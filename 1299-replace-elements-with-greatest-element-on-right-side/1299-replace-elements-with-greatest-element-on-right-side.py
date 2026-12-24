class Solution(object):
    def replaceElements(self, arr):
        n = len(arr)
        res = [-1] * n

        largest = arr[-1]

        for i in range(n - 2 , -1 , -1):
            res[i] = largest
            
            if arr[i] > largest:
                largest = arr[i]


        return res 