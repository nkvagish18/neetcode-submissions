class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ans = []
        path = []
        used = [False] * len(nums)
        def solve():
            if len(path) == len(nums):
                ans.append(path[:])
                return
            for i in range(len(nums)):
                if used[i] == False:
                    path.append(nums[i])
                    used[i] = True
                    solve()
                    path.pop()
                    used[i] = False
        solve()
        return ans