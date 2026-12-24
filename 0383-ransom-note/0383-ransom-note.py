class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:

        d = {}

        for i in range(0,len(magazine)):

            if magazine[i] in d:
                d[magazine[i]] += 1

            else:
                d[magazine[i]] = 1

        count = 0
        for i in range(0,len(ransomNote)):

            if ransomNote[i] in d and d[ransomNote[i]] != 0:
                count += 1
                d[ransomNote[i]] -= 1

            else:

                return False

        if count == len(ransomNote):

            return True

        return False


        
        