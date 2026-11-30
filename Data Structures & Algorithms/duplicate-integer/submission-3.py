class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # use a hash map
        dict = {}

        for i in range(len(nums)):
            if nums[i] in dict:
                return True
            else:
                dict[nums[i]] = 1
        return False