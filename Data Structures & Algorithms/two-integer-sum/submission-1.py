class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h_map = {}

        for index, val in enumerate(nums):
            val_to_find = target - val
            if val_to_find in h_map:
                map_val = h_map[val_to_find]
                if map_val == val_to_find:
                    pass
                return sorted([index, h_map[val_to_find]])
            h_map[val] = index
