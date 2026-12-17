class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = [-n for n in nums]
        heapq.heapify(heap)

        for i in range(k):
            ans = heapq.heappop(heap)
        
        return ans * -1
        