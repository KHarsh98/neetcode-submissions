class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0 
        start = 0
        seen = {}
        for end in range(len(s)):
            if s[end] in seen and seen[s[end]]>=start:
                start = seen[s[end]] + 1
            else:
                res = max(res, end - start + 1)
            
            seen[s[end]] = end

        return res

    



                
            

        