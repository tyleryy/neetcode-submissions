class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        # ex. 3#key (length of word + delimter + word)
        for s in strs:
            res += str(len(s)) + "#" + s
        return res


    def decode(self, s: str) -> List[str]:
        # print(s)
        i = 0
        res = []
        while i < len(s):
            # start at length # (might be multiple digits)
            j = i
            while s[j] != "#": # get all length digits
                j+=1
            length = int(s[i:j])
            res.append(s[j+1:j+1+length])
            i = j+1+length # jump to end of word + 1
        return res