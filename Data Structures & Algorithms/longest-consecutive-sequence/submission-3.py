class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        arr = set(nums)
        max_sol = 0

        for num in arr:

            # Check if num is the beginning of a sequence
            if num - 1 not in arr:

                sol = 1
                current = num

                while current + 1 in arr:
                    current += 1
                    sol += 1

                max_sol = max(max_sol, sol)

        return max_sol

            
