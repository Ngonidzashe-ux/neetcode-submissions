class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        comb = []
        def dfs(i, remainder):
            if not remainder:
                res.append(comb.copy())
                return
            if i >= len(candidates) or candidates[i] > remainder:
                return
            comb.append(candidates[i])
            dfs(i + 1, remainder - candidates[i])

            comb.pop()
            p = i + 1
            while p < len(candidates):
                if candidates[p] != candidates[p-1]:
                    dfs(p, remainder)
                    break
                else:
                    p+=1
        dfs(0, target)
        return res
        