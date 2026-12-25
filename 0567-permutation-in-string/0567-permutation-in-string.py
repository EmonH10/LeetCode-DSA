class Solution:

    def isSame(self, arr1, arr2):
        
        for i in range(0,26):
            if arr1[i] != arr2[i]:
                return False 

        return True

    def checkInclusion(self, s1: str, s2: str) -> bool:

        arr1 = [0]*26

        for i in range(0, len(s1)):

            arr1[ord(s1[i])- ord('a')] += 1


        for i in range(0,len(s2)-len(s1)+1):

            arr2 = [0]*26
            
            index = i
            j = i+len(s1)

            while(index<j):
                arr2[ord(s2[index])-ord('a')] += 1
                index += 1

            if self.isSame(arr1, arr2):

                return True

        return False


        