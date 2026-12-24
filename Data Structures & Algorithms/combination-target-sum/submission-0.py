class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        ans = []
        path = []
        def solve(i,total):
            if total == target:
                ans.append(path[:])
                return
            if i == len(candidates) or total > target:
                return
            path.append(candidates[i])
            solve(i,total+candidates[i])
            path.pop()
            solve(i+1,total)
        solve(0,0)
        return ans