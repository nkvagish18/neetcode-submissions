class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        phone = {
            "2":"abc",
            "3":"def",
            "4":"ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxyz"
        }
        ans = []
        path = []
        def solve(i):
            if i == len(digits):
                ans.append("".join(path))
                return
            letter = phone[digits[i]]
            for ch in letter:
                path.append(ch)
                solve(i+1)
                path.pop()
        solve(0)
        return ans