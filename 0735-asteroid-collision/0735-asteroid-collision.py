class Solution:
    def asteroidCollision(self, nums: list[int]) -> list[int]:


        #  Python's while-else has an important rule:
        #- If the while loop terminates naturally (condition becomes false), else executes.
        #- If the loop terminates using break, else does not execute.

        stack = []

        for i in range(0,len(nums)):

            while(len(stack) > 0 and (stack[-1]>0 and nums[i]<0)):

                if(abs(stack[-1])< abs(nums[i])):
                    stack.pop()

                elif((abs(stack[-1]) == abs(nums[i]))):
                    stack.pop()
                    break

                else:
                    break
            else:
                stack.append(nums[i])

        return stack


                    
        