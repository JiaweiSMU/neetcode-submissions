class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        x = set(nums)
        x_list = sorted(list(x))
        #set already return in sorted order

        if len(nums) == 0:
            return 0

        # print(x_list)

        highest_cnter = 1
        cnter = 1
        for i in range(len(x_list) -1):
            # print(x_list[i], f"{'nums'}")
            # print(cnter, f"{'cnter'}")
            if x_list[i + 1] == x_list[i] + 1:
                cnter += 1
                if cnter > highest_cnter:
                    highest_cnter = cnter
            else:
                cnter = 1
        return highest_cnter 