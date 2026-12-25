"""

Let comb = []
For each digit in digits:
    for each letter that can be represented by digit:
        add the current letter to the combination array
        explore the next digit
        back track
    
If the digit is the last one, add combination copy to the results array.

But there is something off about this:
Lets try again because this is not easily put into code and there is vagueness because we have to be recursive


Let dfs(i) = All possible letter combinations that start at digit[i]
Let base case = when i = len(digits), then we add the current combination we have.
Let res = [], Let comb = []
dfs(i):
    if i >= len(digits):
        res.append(comb.copy())
        return
    digit = digits[i]
    for letter in digitMap:
        comb.append(letter)
        dfs(i+1)
        comb.pop()

What do you think. Do you think I am hiding my understanding somewhere and also is the dfs definition right?
It doesnt feel like dfs(i) is all possible, its like its one of the combinations

"""


class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        digitMap = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "qprs",
            "8": "tuv",
            "9": "wxyz",
        }

        res = []
        comb = []
        def dfs(i):
            if i >= len(digits):
                res.append("".join(comb))
                return
            digit = digits[i]
            for char in digitMap[digit]:
                comb.append(char)
                dfs(i+1)
                comb.pop()
            
        dfs(0)
        return res