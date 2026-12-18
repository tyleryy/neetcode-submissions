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
            # if s[i] == "#":
            #     length = int(s[i-1])
            #     res.append(s[i+1:i+1+length])
            #     i = i+length
            # i += 1

            # start at length # (might be multiple digits)

            j = i
            while s[j] != "#":
                j+=1
            length = int(s[i:j])

            res.append(s[j+1:j+1+length])

            i = j+1+length
        return res



        
        return res