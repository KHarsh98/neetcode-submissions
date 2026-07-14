class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0 
        seen={}
        count = 0
        i = 0
        while i < len(s):
            c = s[i]
            if c in seen:
                res = max(res, count)
                # reset i to one char +1 to the last found location
                i = seen[c] + 1
                seen = {} # reset back to empty set
                count = 0 # reset back to empty count
            else:
                seen[c] = i
                count+=1
                i+=1

        return max(res, count)

    



                
            

        