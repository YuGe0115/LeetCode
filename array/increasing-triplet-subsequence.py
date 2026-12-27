class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        #greedy
        first_min = float("inf")
        second_min = float("inf")
        for i in nums:
            if i <= first_min:
                first_min = i
            elif first_min < i <= second_min:
                second_min = i
            else:
                return True
        return False
        