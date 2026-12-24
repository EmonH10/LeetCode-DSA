class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:

        d = {}
        distance = float("inf")

        for i in range(0,len(nums)):
            
            if nums[i] in d:
                distance = min(distance, abs(d[nums[i]]-i))
                d[nums[i]] = i
            
            else:
                d[nums[i]] = i

        if distance <= k:
            return True 

        return False

        