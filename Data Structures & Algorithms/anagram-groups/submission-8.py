import copy
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        # arr_copy = copy.copy(strs)
        final_arr = []
        for idx, val in enumerate(strs):
            sorted_str = sorted(val)
            sorted_str = "".join(sorted_str)
            if sorted_str in seen:
                seen[sorted_str].append(val)
            else:
                seen[sorted_str] = [val]
        
        for key, value in seen.items():
            # print(f"{key}: {value}")
            final_arr.append(value)
            # temp_arr = []
            # for i in value:
            #     temp_arr.append(strs[i])
            # final_arr.append(temp_arr)
        return final_arr