class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict1 = {}

        for x in nums:
            if x in dict1:
                dict1[x] += 1
            else:
                dict1[x] = 1

        l = sorted(dict1, key=dict1.get)
        l.reverse()
        return l[:k]