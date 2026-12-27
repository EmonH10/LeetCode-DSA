class Solution:
    def largestAltitude(self, gain: list[int]) -> int:

        prefixSum = [0]*len(gain)

        prefixSum[0] = gain[0]

        for i in range(1,len(gain)):

            prefixSum[i] = prefixSum[i-1] + gain[i]

        
        maximum = 0

        for i in range(0, len(gain)):

            maximum = max(maximum, prefixSum[i])

        return maximum

        