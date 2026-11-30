class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        nums.sort(reverse=True)
        totalSum = sum(nums)
        def backtrack(idx, currSum):
            if idx == len(nums):
                if currSum == totalSum / 2:
                    return True
                return False
            if currSum > totalSum / 2:
                return False

            if backtrack(idx + 1, currSum + nums[idx]):
                return True
            if backtrack(idx + 1, currSum):
                return True
            
            return False

        return backtrack(0, 0)