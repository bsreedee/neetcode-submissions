class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)-1):
            value = target - nums[i]
            if value in nums[i+1:]:
                another_index = nums.index(value, i+1)
                return [i, another_index]