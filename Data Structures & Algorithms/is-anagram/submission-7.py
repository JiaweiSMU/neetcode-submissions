class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        len_s = len(s)
        len_t = len(t)

        dictt = {}

        if len_s != len_t:
            return False
        else:
            for i in s:
                if i not in dictt:
                    dictt[i] = 1
                else:
                    dictt[i] += 1

        for letter_t in t:
            if letter_t not in dictt or dictt[letter_t] == 0:
                return False
            else:
                dictt[letter_t] -=1
        return True