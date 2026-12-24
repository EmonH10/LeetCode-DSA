class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:

        answer = []
        res1 = []
        res2 = []

        d1 = {}
        d2 = {}

        for i in range(0,len(nums1)):

            if nums1[i] in d1:
                d1[nums1[i]] += 1

            else:
                d1[nums1[i]] = 1

        for i in range(0,len(nums2)):

            if nums2[i] in d2:
                d2[nums2[i]] += 1

            else:
                d2[nums2[i]] = 1

        for i in range(0, len(nums1)):
            if nums1[i] not in d2 and nums1[i] not in res1:
                res1.append(nums1[i])


        for i in range(0,len(nums2)):

            if nums2[i] not in d1 and nums2[i] not in res2:
                res2.append(nums2[i])

        answer.append(res1)
        answer.append(res2)

        return answer

    
        