class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # essentially, we have a maxheap where every time we push a new item in, we want to make sure that we pop off every object that's expired (or i - index) > k. we have the initial loop to make sure that our first window is size k and take the max of that. for every element after, we have to take the max, but pop off anything that is expired.
        max_heap = []
        res = []
        for i in range(k):
            heapq.heappush(max_heap, (-nums[i], i))
        res.append(-max_heap[0][0])
        for i in range(k, len(nums)):
            heapq.heappush(max_heap, (-nums[i], i))

            while i - max_heap[0][1] + 1 > k:
                heapq.heappop(max_heap)
            res.append(-max_heap[0][0])
            
        return res