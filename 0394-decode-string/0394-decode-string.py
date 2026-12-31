class Solution:
    def decodeString(self, s: str) -> str:

        stack = []
        

        for i in range(0,len(s)):

            if s[i] != "]":
                stack.append(s[i])

            else:

                subString = ""
                #Extract sunstring until [
                while(len(stack)>0 and stack[-1] != '['):

                    subString = stack.pop() + subString

                #Remove [
                stack.pop()

                #Extract Number
                number = ""

                while(len(stack)>0 and stack[-1].isdigit()):
                    number = stack.pop() + number

                #Repeat Substring 
                decode = subString * int(number)

                #Push decode string
                stack.append(decode)

        return "".join(stack)




            
        