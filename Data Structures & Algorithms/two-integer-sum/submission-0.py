class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        new_dict = {}

        for i in range(len(nums)):
            val = target - nums[i]
            print(val,i)
            if val not in new_dict:
                new_dict[nums[i]] = i
            else:
                return [new_dict[val], i]