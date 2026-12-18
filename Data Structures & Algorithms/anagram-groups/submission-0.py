class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        res = defaultdict(list) # map char counts to anagram lists

        for s in strs:
            count = [0] * 26

            for c in s: # count chars freq
                # ord == char ASCII value
                count[ord(c) - ord("a")] += 1 
            
            res[tuple(count)].append(s) 
            # key freqs as tuple (immutable)
            # append any string that matches that freq (value is list)
        
        return res.values() # convert to list of lists

                