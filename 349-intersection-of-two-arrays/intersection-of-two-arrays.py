class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        seta=set(nums1)
        setb=set(nums2)
        return list(seta.intersection(setb))
        