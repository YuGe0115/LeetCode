class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        nums_sorted = sorted(nums)
        left = 0
        right = len(nums) - 1
        counter = 0

        while left < right:
            if nums_sorted[left] + nums_sorted[right] == k:
                counter += 1
                left += 1
                right -= 1
            elif nums_sorted[left] + nums_sorted[right] < k:
                left += 1
            elif nums_sorted[left] + nums_sorted[right] > k:
                right -= 1
        return counter

        