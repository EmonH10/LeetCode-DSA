class Solution:
    def merge(self, nums: list[list[int]]) -> list[list[int]]:

        nums.sort(key = lambda x: x[0])

        result = [nums[0]]
        index = 0

        for i in range(1,len(nums)):

            if nums[i][0] <= result[index][1]:
                result[index][1] = max(result[index][1], nums[i][1])

            else:
                result.append(nums[i])
                index += 1

        return result

        