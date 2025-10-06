from collections inport Counter
class Solution
    def topKFrequent(self, nums: List[int], k:int) -> List[int]:
        c = counter(nums)
        min_heap = []
        for num, freq in c.items();
            heappush(min_heap, (freq, num))
            if len(min_heap) > k:
                heappush(min_heap)
        return [item[1]for item in min_heap]
