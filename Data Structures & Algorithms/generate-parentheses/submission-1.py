"""
We have 2*n positions. 
At each position, decide to either put an opening or closing bracket
Constraints:
Openings = n
Closings = n

Base case: append a string that is length of 2n
Either find where to constrain the number of opening and closing




"""

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        comb = []


        def dfs(numOpen, numClose):
            if len(comb) == 2*n:
                res.append("".join(comb))
                return
            if len(comb) > 2*n:
                return 
            if numOpen < n:
                comb.append("(")
                dfs(numOpen+1, numClose)
                comb.pop()
            if numOpen > numClose:
                comb.append(")")
                dfs(numOpen, numClose+1)
                comb.pop()
        dfs(0, 0)
        return res
        