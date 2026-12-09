class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        first_index = {}
        for i, val in enumerate(nums):
            prev_val = target - val
            if prev_val in first_index:
                return [first_index[prev_val], i]
            first_index[val] = i