class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:

        result = float("-inf")
        
        currentSum = 0
        for i in range(0,k):
            currentSum += nums[i]

        result = (currentSum/k)
        print(result)

        newSum = 0

        for i in range(k, len(nums)):

            newSum = currentSum + nums[i] - nums[i-k]
            
            result = max(result, newSum/k)

            currentSum = newSum

        return result
        