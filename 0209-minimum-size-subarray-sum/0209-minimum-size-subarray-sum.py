class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:

        i = 0
        currentSum = 0
        length = float("inf")
        minLength = float("inf")

        for j in range(0,len(nums)):

            currentSum += nums[j]

            while(i<=j and currentSum >= target):
                length = j-i+1
                currentSum -= nums[i]
                i+=1

            minLength = min(minLength, length)
            print(minLength)

        if minLength == float("inf"):
            return 0

        return minLength

        