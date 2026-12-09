class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        other_number = {}
        for i in range(len(nums)):
            if nums[i] in other_number:
                return [other_number[nums[i]], i]
            other_value = target - nums[i]
            other_number[other_value] = i