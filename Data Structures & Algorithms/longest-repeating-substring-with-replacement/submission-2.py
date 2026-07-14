class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        count = {} # count freq of each character in the window

        i = 0
        ans = 0

        for j in range(len(s)):
            # add s[j] freq to count
            
            count[s[j]] = count.get(s[j], 0) + 1

            # find max char freq
            maxF = max(count.values())

            while (j-i+1) - maxF > k:
                count[s[i]]-=1
                i+=1

            ans = max(j-i+1, ans)

            

        return ans



