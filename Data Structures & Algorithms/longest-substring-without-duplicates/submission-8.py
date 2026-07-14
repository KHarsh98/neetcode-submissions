class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        if len(s) == 1:
            return 1

            
        charset = set()

        left, right = 0, 1

        charset.add(s[left])
        ans = 0

        while right < len(s):

            while right < len(s) and s[right] not in charset:
                charset.add(s[right])
                right+=1
            
            charset.remove(s[left])
            length = right - left
            ans = max(ans, length)

            left+=1

        return ans






    



                
            

        