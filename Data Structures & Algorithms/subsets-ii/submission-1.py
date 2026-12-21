class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        subset = []
        nums.sort()
        def dfs(i):
            if i >= len(nums):
                res.append(subset.copy())
                return
            subset.append(nums[i])
            dfs(i + 1)
            subset.pop()
            
            p = i + 1
            while p < len(nums) and nums[p] == nums[p-1]:
                p+=1
            dfs(p)
        dfs(0)
        return res
        