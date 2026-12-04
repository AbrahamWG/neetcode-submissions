import heapq 

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for n in nums:
            if n not in count:
                count[n] = 0
            count[n] -= 1
        hp = [] 
        for num, cnt in count.items():
            heapq.heappush(hp, (cnt, num))
            
        res = []
        for _ in range(k):
            res.append(heapq.heappop(hp)[1])
        return res