class Solution:
    def isValid(self, s: str) -> bool:
        match_map = {
            "}": "{",
            "]": "[",
            ")" : "("
        }
        stack = []
        for c in s:
            if c in match_map:
                if stack and stack[-1] == match_map[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)

        return True if not stack else False
       
