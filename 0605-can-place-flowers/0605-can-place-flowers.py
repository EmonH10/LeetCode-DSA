class Solution:

    def canPlaceFlowers(self, nums: list[int], n: int) -> bool:

        count = 0

        if(len(nums) == 1 and nums[0] == 0):
            nums[0] = 1
            count += 1

        if(len(nums)>1 and nums[1] == 0 and nums[0] == 0):
            nums[0] = 1
            count += 1

        for i in range(1, len(nums)-1):

            if nums[i-1] == 0 and nums[i+1] == 0 and  nums[i] == 0:
                nums[i] = 1
                count +=1 

        if(len(nums)>1 and nums[-1] == 0 and nums[-2] == 0):
            nums[-1] = 1
            count += 1

        if count >= n:
            return True 

        return False
        