class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # sort the array
        # build a heap 
        # python has a built-in min-heap 

        count = defaultdict(int)
        for num in nums:
            count[num] = 1 + count[num]

        heap = []
        for num in count.keys():
            heapq.heappush(heap, (count[num], num))
            if len(heap) > k:
                heapq.heappop(heap)
        
        ans = []
        while k > 0:
            ans.append(heapq.heappop(heap)[1])
            k -= 1
        return ans