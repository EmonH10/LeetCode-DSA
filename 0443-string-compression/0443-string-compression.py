class Solution:
    def compress(self, nums: list[str]) -> int:

        index = 0
        i = 0
        while(i<len(nums) and index< len(nums)):
            
            char = nums[i]
            count = 0
            while(i<len(nums) and char == nums[i]):
                count += 1
                i+=1
            
            nums[index] = char
            index += 1

            if(count>1 and count<10):
                nums[index] = str(count)
                index += 1

            elif(count>= 10):
                res = []
                while(count>0):
                    res.append(count%10)
                    count = count//10

                res.reverse()
                for j in range(0,len(res)):
                    nums[index] = str(res[j])
                    index += 1

        return index



            


        pritn



        