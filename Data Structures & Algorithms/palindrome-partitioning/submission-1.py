"""
The idea here is:
Start out with substrings of length 1:
    Create an empty list
    if a substring is a palindrome:
        add it to the list
    else:
        break
    if all substrings are palindrone, add this list to the results list.


Let dfs(i, length) = return true if the substring that starts from index i with length length is a s


"""


class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        comb = []
        def isPalindrome(string):
            l, r = 0, len(string) - 1
            while l <= r:
                if string[l] != string[r]:
                    return False
                l+=1
                r-=1
            return True
        def dfs(start):
            if start == len(s):
                res.append(comb.copy())
                return 
            for end in range(start + 1, len(s) + 1):
                subString = s[start:end]
            
                if isPalindrome(subString):
                    comb.append(subString)
                    dfs(end)
                    comb.pop()
            
        dfs(0)
        return res
        
        
            
        