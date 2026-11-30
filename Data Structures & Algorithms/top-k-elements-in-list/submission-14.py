class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        tracker = {}
        final_arr = []

        for i in nums:
            if i in tracker:
                tracker[i] += 1
            else:
                tracker[i] = 1
        
        # print(tracker)
        # Sort the dict
        for val in sorted(tracker, key= tracker.get, reverse=True):
            # print(f"{val}: {tracker[val]}")
            if k != 0:
                final_arr.append(val)
                k -= 1
        return final_arr
        # for val, appearance in sorted(tracker.items(), key=lambda item:item[1], reverse=True):
        #     print(f"{val}: {appearance}")