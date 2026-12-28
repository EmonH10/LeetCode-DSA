class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:

        result = [False]*len(candies)
        print(len(result))
        maximum = 0
        
        for i in range(0, len(candies)):
            maximum = max(maximum, candies[i])

        for i in range(0, len(candies)):

            if candies[i] + extraCandies >= maximum:
                result[i] = True

        return result
        