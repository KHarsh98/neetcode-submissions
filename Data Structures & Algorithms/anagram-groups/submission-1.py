class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        anaMap = {}

        for s in strs:
            alpha = [0] * 26

            for c in s:
                alpha[ord(c)-ord('a')]  += 1

            
            key = tuple(alpha)

            if key in anaMap:
                anaMap[key].append(s)
            else:
                anaMap[key] = [s]
            

        print(anaMap.values())

        return [*anaMap.values()]

        

        

        