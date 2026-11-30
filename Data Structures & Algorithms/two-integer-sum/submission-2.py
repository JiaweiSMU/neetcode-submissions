class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h_map = {}

        for index, val in enumerate(nums):
            val_to_find = target - val
            if val_to_find in h_map:
                return sorted([index, h_map[val_to_find]])
            h_map[val] = index
