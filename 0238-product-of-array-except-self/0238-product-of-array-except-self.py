class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:

        prefixProd = [1]*len(nums)
        suffixProd = [1]*len(nums)
        result = [0]*len(nums)

        for i in range(1, len(nums)):

            prefixProd[i] = prefixProd[i-1]*nums[i-1]

        for i in range(len(nums)-2, -1, -1):

            suffixProd[i] = suffixProd[i+1]*nums[i+1]

        for i in range(0,len(nums)):
            result[i] = prefixProd[i]*suffixProd[i]

        return result
        