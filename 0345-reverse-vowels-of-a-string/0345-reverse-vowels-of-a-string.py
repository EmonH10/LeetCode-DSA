class Solution:
    def reverseVowels(self, nums: str) -> str:

        vowels = "aeiouAEIOU"

        nums = list(nums)

        i = 0
        j = len(nums)-1

        while(i<j):

            if nums[i] in vowels and nums[j] in vowels:
                nums[i],nums[j] = nums[j], nums[i]
                i+=1
                j-=1
            
            elif nums[i] not in vowels:
                i+=1

            elif nums[j] not in vowels:
                j-=1
        
        return "".join(nums)