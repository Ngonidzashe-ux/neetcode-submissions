
"""
A subset is a set that contains anywhere from 0 to all the elements found in the main set.
For each element, we need to have a decisiohn tree on wether to include it in the current list or exclude it

[], [1], [2], [1,2], [3]
"""
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        output = []
        output.append([])
        for num in nums:
            n = len(output)
            for i in range(n):
                x = output[i][:]
                x.append(num)
                output.append(x)
        return output
                
        