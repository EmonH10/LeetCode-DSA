class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:

        pre = [0]*len(nums)
        post = [0]*len(nums)

        pre[0] = nums[0]
        for i in range(1, len(nums)):
            pre[i] = min(nums[i], pre[i-1])

        post[len(nums)-1] = nums[len(nums)-1]
        for i in range(len(nums)-2, -1, -1):
            post[i] = max(nums[i], post[i+1])

        for i in range(0,len(nums)):

            if pre[i] < nums[i] < post[i]:
                return True 

        return False
        