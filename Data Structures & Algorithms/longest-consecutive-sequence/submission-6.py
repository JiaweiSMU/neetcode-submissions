class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        '''Solution 1'''
        # if len(nums) == 0:
        #     return 0

        # # remove dupliates & sort them    
        # x = set(nums)
        # x_list = sorted(list(x))

        # # init counter
        # highest_cnter = 1
        # cnter = 1

        # # print(x_list)

        # # loop until the second last digit
        # for i in range(len(x_list) -1):
        #     # print(x_list[i], f"{'nums'}")
        #     # print(cnter, f"{'cnter'}")
        #     if x_list[i] == x_list[i + 1] - 1:
        #         cnter += 1
        #         if cnter > highest_cnter:
        #             highest_cnter = cnter
        #     else:
        #         cnter = 1
        # return highest_cnter 
        '''Solution 2'''

        numSet = set(nums)
        longest = 0

        for n in nums:
            # check if it's the start of a sequence
            if (n-1) not in numSet:
                length = 0
                while (n + length) in numSet:
                    length += 1
                if length > longest:
                    longest = length
        return longest