class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """ Solu 1 """
        # tracker = {}
        # final_arr = []

        # for i in nums:
        #     if i in tracker:
        #         tracker[i] += 1
        #     else:
        #         tracker[i] = 1
        
        # # print(tracker)
        # # Sort the dict
        # for val in sorted(tracker, key= tracker.get, reverse=True):
        #     # print(f"{val}: {tracker[val]}")
        #     if k != 0:
        #         final_arr.append(val)
        #         k -= 1
        # return final_arr
        # # for val, appearance in sorted(tracker.items(), key=lambda item:item[1], reverse=True):
        # #     print(f"{val}: {appearance}")
        """ Solu 2"""
        freq = {}
        # Count num of occurence
        for i in nums:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1
        
        # Bucket sort
        buckets = [[] for i in range(len(nums) + 1)]
        # To append things into the bucket sort
        for num, count in freq.items():
            buckets[count].append(num)
        
        # print(buckets)

        # Return top K elements, by looping through the bucket from the last to the first
        return_arr = []
        for c in range(len(buckets) -1, 0 , -1):
            # the above is the index itself
            # below is to access the value within the index
            for n in buckets[c]:
                return_arr.append(n)
                # return condition
                if len(return_arr) == k:
                    return return_arr

