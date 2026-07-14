class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        vocab = {
            "2": ["a", "b", "c"],
            "3": ["d", "e", "f"],
            "4": ["g", "h", "i"],
            "5": ["j", "k", "l"],
            "6": ["m", "n", "o"],
            "7": ["p", "q", "r", "s"],
            "8": ["t", "u", "v"],
            "9": ["w", "x", "y", "z"]
        }

        ans = []

        def dfs(curr, i):

            if len(curr) == len(digits):
                ans.append("".join(curr))
                return
            if i >= len(digits):
                return

            chars = vocab[digits[i]]

            # add first char
            curr.append(chars[0])
            dfs(curr, i+1)
            curr.pop()

            # add second char
            curr.append(chars[1])
            dfs(curr, i+1)
            curr.pop()

            # add third char
            curr.append(chars[2])
            dfs(curr, i+1)
            curr.pop()

            if len(chars) == 4:
                curr.append(chars[3])
                dfs(curr, i+1)
                curr.pop()

            return

        dfs([], 0)

        return ans




        










         