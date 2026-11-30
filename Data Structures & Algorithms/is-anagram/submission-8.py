class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # sorted_s = sorted(s)
        # sorted_t = sorted(t)

        # if sorted_s == sorted_t:
        #     return True
        # return False
        hash_map_s = {}
        hash_map_t = {}

        for i in s:
            if i not in hash_map_s:
                hash_map_s[i] = 1
            hash_map_s[i] += 1
        for i in t:
            if i not in hash_map_t:
                hash_map_t[i] = 1
            hash_map_t[i] += 1
        
        if hash_map_s == hash_map_t:
            return True
        return False