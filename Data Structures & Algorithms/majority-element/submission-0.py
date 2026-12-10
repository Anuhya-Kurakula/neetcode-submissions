class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        n = len(nums)
        k = n // 2

        nums.sort()

        element = nums[n // 2]  

        m = nums.count(element)

        if m > k:
            return element