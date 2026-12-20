
#Let dfs(i) = Decision to either include i or exclude i to reach the remaining amount remaining.

class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        res = []
        comb = []

        def dfs(i, remaining):
            if not remaining:
                res.append(comb.copy())
                return
            if i >= len(nums) or nums[i] > remaining:
                return

            #include
            comb.append(nums[i])
            dfs(i, remaining - nums[i])

            #exclude
            comb.pop()
            dfs(i + 1, remaining)
        dfs(0, target)
        return res
        
        