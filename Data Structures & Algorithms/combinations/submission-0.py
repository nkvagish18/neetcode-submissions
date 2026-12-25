class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        ans = []
        path = []
        def solve(start):
            if len(path) == k:
                ans.append(path[:])
                return
            if len(path) >= k:
                return
            for i in range(start,n+1):
                path.append(i)
                solve(i+1)
                path.pop()
        solve(1)
        return ans