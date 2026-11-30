class Solution:

    def encode(self, strs: List[str]) -> str:
        '''method 1'''
        # s = ''
        # for i in range(len(strs)):
        #     s += strs[i] + '∑'
        # return s
        '''method 2'''
        s = ''
        for i in strs:
            charc_len = len(i)
            s += str(charc_len) + "#" + i + "#"
        return s

    def decode(self, s: str) -> List[str]:
        print(s)
        res = []
        word = ''

        index = 0
        while index < len(s):
            stop_val = s.find("#", index)
            charc_len = int(s[index : stop_val])
            # charc_len = int(s[index])
            word = s[stop_val + 1 : stop_val + charc_len +1]
            print(word)
            res.append(word)

            # Increment, to find the next number
            index = stop_val + 1 + charc_len + 1
        return res

        '''method 2'''
        # new = s.split('∑')
        # new.pop(-1)
        # return new