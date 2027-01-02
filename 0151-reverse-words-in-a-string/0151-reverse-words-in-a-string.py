class Solution:
    def reverseWords(self, s: str) -> str:

        s = s.strip()
        s = list(s)

        i = 0
        j = len(s)-1

        while(i<j):
            s[i],s[j] = s[j],s[i]
            i+=1
            j-=1 

        i = 0

        result = ""

        while(i<len(s)):

            word = ""

            while(i<len(s) and s[i] != " "):
                word = word + s[i]
                i+=1

            i+=1

            if word == "":
                continue
            
            l = 0
            h = len(word)-1

            word = list(word)

            while(l<h):
                word[l], word[h] = word[h], word[l]
                l+=1
                h-=1

            word = "".join(word)


            result += word
            result += " "
            

        return result.strip()


            

        