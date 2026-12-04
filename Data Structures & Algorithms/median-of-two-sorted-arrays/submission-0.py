class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # the worst absolute way is to concatenate the 2 arrays and then sort and find the median lol
        added_sorted = sorted(nums1 + nums2)
        mid = len(added_sorted) // 2
        if len(added_sorted) % 2:
            return added_sorted[mid]
        return (added_sorted[mid] + added_sorted[mid - 1]) / 2