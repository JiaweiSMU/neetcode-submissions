class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        '''Solution 1'''
        # index = 0
        # res = []
        # for i in range(len(nums)):
        #     val = 1
        #     for x in range(len(nums)):
        #         if x != index:
        #             val *= nums[x]
        #     res.append(val)
        #     index += 1
        # return res

        '''Solution 2'''
        # res = []
        # prefix = []
        # postfix = [1] *len(nums)

        # #prefix
        # prefix_val = 1
        # for i in range(len(nums)):
        #     prefix.append(prefix_val)
        #     prefix_val *= nums[i]
        
        # # fill up postfix
        # postfix_val = 1
        # for i in range(len(nums)-1, -1, -1):
        #     postfix[i] = postfix_val
        #     postfix_val *= nums[i]

        # # print(prefix)
        # # print(postfix)

        # # output
        # for i in range(len(nums)):
        #     val = prefix[i] * postfix[i]
        #     res.append(val)

        # return res
        
        '''Solution 3'''
        res = []
        
        running = 1
        # prefix pass
        for i in range(len(nums)):
            res.append(running)
            running *= nums[i]
        
        # postfix pass
        running = 1
        for i in range(len(nums) -1, -1, -1):
            res[i] = res[i] * running
            running *= nums[i]

        return(res)

