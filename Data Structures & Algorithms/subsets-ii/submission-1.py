class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans = [[]]
        for i in range(len(nums)):
            subsets = []
            for sub in ans:
                temp = sub + [nums[i]]
                if temp not in ans:
                    subsets.append(temp)
            ans.extend(subsets)
        return ans