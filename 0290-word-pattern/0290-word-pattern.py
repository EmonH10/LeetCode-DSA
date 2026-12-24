class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:

        s = s.split()

        if len(s) != len(pattern):
            return False

        d = {}

        for i in range(0,len(pattern)):

            if pattern[i] in d:
                if d[pattern[i]] != s[i]:
                    return False 

            else:
                if s[i] in d.values():
                    return False
                d[pattern[i]] = s[i]

        return True
        