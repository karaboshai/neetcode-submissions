class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = []
        dic ={}

        for u in nums:
            if u in dic:
                dic[u] += 1
            elif u not in dic:
                dic[u] = 1

        for i in range(k):
            maxK = max(dic, key=dic.get)
            result.append(maxK)
            dic.pop(maxK)

        return result
             
        