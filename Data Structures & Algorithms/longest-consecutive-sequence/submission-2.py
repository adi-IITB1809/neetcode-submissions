class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        arr1 = set()
        if len(nums) == 0:
            return 0
            
        for i in range(len(nums)):
            arr1.add(nums[i])

        arr = sorted(arr1)
        sol = 1
        max_sol = 1
        for i in range(len(arr)-1):
            if arr[i+1]-arr[i] == 1:
                sol+=1
                max_sol = max(max_sol, sol)
            else:
                sol = 1

        return max_sol
            

            
