class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        valid = ""
        for c in s:
            if c.isalnum():
                valid+=c

        valid = valid.lower()
            
        for index, c in enumerate(reversed(valid)):
            print(f'c: {c}, valid[index]: {valid[index]}')
            if c != valid[index]:
                return False

        return True

        




        
