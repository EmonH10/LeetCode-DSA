class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:

        n = len(g)
        m = len(s)

        g.sort()
        s.sort()

        i = 0
        j = 0

        while(j<m and i<n):

            if g[i] <= s[j]:
                i+=1

            j+=1

        return i
        