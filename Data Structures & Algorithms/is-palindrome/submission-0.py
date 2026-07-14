class Solution:
    def isPalindrome(self, s: str) -> bool:
        res = True
        st = ""
        for c in s:
            if c.isalnum():
                st+=c.lower()

        print (st)
        i, j = 0, len(st)-1


        while i < j:
            if st[i] != st[j]:
                res = False
                break
        
            i+=1
            j-=1

        return res

        