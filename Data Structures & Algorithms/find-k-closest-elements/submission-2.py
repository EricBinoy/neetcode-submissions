class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:

        gg = []
        res = []

        for num in arr:
            temp = abs(x - num)
            gg.append([temp, num])

        gg.sort()

        for i in range(k):
            res.append(gg[i][1])

        res.sort()

        return res