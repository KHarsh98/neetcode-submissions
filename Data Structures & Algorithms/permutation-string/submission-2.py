class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        if len(s1) > len(s2):
            return False

        cs1, cs2 = [0] * 26, [0] * 26

        for c in s1:
            cs1[ord(c)-ord('a')]+=1

        for i in range(len(s1)):
            cs2[ord(s2[i])-ord('a')]+=1

        if cs1 == cs2:
            return True

        l = 0

        for r in range(len(s1), len(s2)):
            index = ord(s2[r]) - ord('a')
            cs2[index] +=1

            while r-l+1 > len(s1):
                cs2[ord(s2[l])-ord('a')]-=1
                l+=1
            print(f'CS2 - {cs2}')
            if cs1 == cs2:
                return True
        
        


        
            

        return False

            