class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:

        if str1 + str2   != str2 + str1:
            return ""

        n1 = len(str1)
        n2 = len(str2)

        gcd = 0

        for i in range(1, min(n1, n2)+1):

            if n1%i == 0 and n2%i == 0:
                gcd = i
        
        return str1[:gcd]