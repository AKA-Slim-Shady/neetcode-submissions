class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        if len(nums) == 0:
            return 0
        
        s = set(nums)

        start = set()

        for i in s:
            if i-1 not in s:
                start.add(i)
        
        ret = 0

        for i in start:
            temp = i
            count = 0
            while temp in s:
                count += 1
                temp += 1
            ret = max(ret , count)
        
        return ret

