
"""
The minimum cost to reach the top of the staircase can either be the minimum cost to reach the prev stair case + the cost to take a step from that stair case or minimim cost of the prev prev and the cost from that stair. If we let dp[i] = minimum cost to reach stair case i, then we essentially have dp[i] = min(dp[i-1] + cost[i-1], dp[i-2] + cost[i-2]). When calculating the dp[i-1], the dp[i-2] + cost[i-2] is involved too, so this has overlapping subproblems and therefore its a dynamic programming problem. 



"""
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        dp = [float("inf")] * (n+1)
        dp[0] = 0
        dp[1] = 0
        for i in range(2, n+1):
            dp[i] = min(dp[i-1] + cost[i-1], dp[i-2] + cost[i-2])

        return dp[n]
        