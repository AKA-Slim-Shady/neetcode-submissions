class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}
        
        for i in strs:
            ch = tuple(sorted(i))
            if ch not in d:
                d[ch] = [i]
            else:
                d[ch].append(i)

        ret = [i for i in d.values()]
        return ret
        
            



