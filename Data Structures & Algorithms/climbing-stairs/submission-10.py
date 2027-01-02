"""
Understand:
Return the number of distinct ways to climb the staircase given that you can only climb with either 1 or 2 steps. The top of the stairs is stair n and you start on the group.

Matching:
This is a dynamic programming problem because similar to recursion, I can break the problem down into subproblems and solve them and combine them to find the our answer.

let dp[n] = The number distinct ways to climb to the nth of the staircase
To find that, I just need to know what the number of distinct ways to get to n -1 and n-2 is and add them together because once i get to either of those, i can use my 1 or 2 stteps to get to the final.

Base case is dp[0] = 1 and dp[1] = 1 because there is only one way to get to stare 0 or 
Not sure if this is bottom up or top down

"""


class Solution:
    def climbStairs(self, n: int) -> int:

        dp = [1] * (n+ 1)
        for i in range(2, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]
        return dp[n]
