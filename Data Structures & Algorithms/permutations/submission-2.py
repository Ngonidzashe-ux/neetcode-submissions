"""
My understanding is that we can do include and exclude but we would have to wrap around and once the the arry is greater than the lenght of nums, then we return that

"""


class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        used = set()
        perm = []

        def dfs(used):
            if len(perm) == len(nums):
                res.append(perm.copy())
                return 
            
            for num in nums:
                if num not in used:
                    perm.append(num)
                    used.add(num)
                    dfs(used)
                    perm.pop()
                    used.remove(num)
        dfs(used)
        return res
            
        