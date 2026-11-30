import copy
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        arr_copy = copy.copy(strs)
        final_arr = []
        for idx, val in enumerate(arr_copy):
            sorted_str = sorted(val)
            sorted_str = "".join(sorted_str)
            if sorted_str in seen:
                seen[sorted_str].append(idx)
            else:
                seen[sorted_str] = [idx]
        
        for key, value in seen.items():
            temp_arr = []
            for i in value:
                temp_arr.append(strs[i])
            final_arr.append(temp_arr)
            # print(final_arr)
        return final_arr