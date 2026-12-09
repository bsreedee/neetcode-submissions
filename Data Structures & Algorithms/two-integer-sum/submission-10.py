class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        other_number = {}
        for i in range(len(nums)):
            value = target - nums[i]

            if value in other_number:
                return [other_number[value], i]
            other_number[nums[i]] = i