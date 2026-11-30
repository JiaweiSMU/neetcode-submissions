class Solution:

    def encode(self, strs: List[str]) -> str:
        # print(strs)
        s = ''
        x = len(strs) -1
        for i in range(len(strs)):
            s += strs[i] + '∑'
        return s

    def decode(self, s: str) -> List[str]:
        new = s.split('∑')
        new.pop(-1)
        return new
        #  return s.split('∑')