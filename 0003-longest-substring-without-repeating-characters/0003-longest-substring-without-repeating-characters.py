class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        maximum = 0
        length = 0
        i = 0
        d = {}

        for j in range(0, len(s)):

            if s[j] in d:
                i = max(i,d[s[j]]+1) #To prevent it going to backword
                d[s[j]] = j 
                length = (j-i+1)

            else:
                d[s[j]] = j
                length = (j-i+1)

            maximum = max(maximum, length)

        return maximum
        