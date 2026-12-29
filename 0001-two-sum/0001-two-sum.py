class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:

        d = {}

        for i in range(0, len(nums)):
            
            second = target - nums[i]

            if second in d:
                return [i, d[second]]

            else:
                d[nums[i]] = i


                
        