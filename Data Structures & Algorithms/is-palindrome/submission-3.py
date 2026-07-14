class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        ans = True
        i , j = 0, len(s)-1
        while (i < j):
            if (not s[i].isalnum()):
                i+=1 
                continue
            elif (not s[j].isalnum()):
                j-=1
                continue

            if (s[i].lower() != s[j].lower()):
                ans = False
                break

            i+=1
            j-=1

        return ans

            


        