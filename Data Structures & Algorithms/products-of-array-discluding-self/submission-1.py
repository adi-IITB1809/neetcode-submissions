class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        p = 1
        zero = 0
        n = len(nums)
        for i in range(n):
            if nums[i]==0:
                zero+=1
            else:
                p = p*nums[i]

        arr = [0]*n
        if zero>=2:
            return [0]*n
        elif zero==1:   
            for j in range(n):
                if nums[j] != 0:
                    arr[j] = 0
                else:
                    arr[j] = p
            return arr

        else:
            for k in range(n):
                arr[k] = p//nums[k]
            return arr   