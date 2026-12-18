
"""
Understand:

Return the area of the largest rectangle that can be formed 

Plan:

Go through each bar:
    let h = height of the current bar:
    let w = 1
    while the height of the next bar is > h:
        w+=1
    while the height of the previous bar > h:
        w
    area = h * w
    maxArea = max(maxArea, area)
return maxArea

class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        maxArea = 0
        for i in range(len(heights)):
            w, h = 1, heights[i]
            j = i + 1
            while j < len(heights) and heights[j] >= h:
                w+=1
                j+=1
            j = i - 1
            while j >= 0 and heights[j] >= h:
                w+=1
                j-=1
            maxArea = max(maxArea, w * h)
        return maxArea
"""

#We want to find the nearest shortest bar on the left and right of a bar. Then calculate that area as potential for the max area
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        prefix = [-1] * len(heights)
        stack = []
        for i, h in enumerate(heights):
            while stack and heights[stack[-1]] >= h:
                stack.pop()
            if stack:
                prefix[i] = stack[-1]
            stack.append(i)
        
        postfix = [len(heights)] * len(heights)
        stack = []
        for i in range(len(heights) - 1, -1, -1):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()
            if stack:
                postfix[i] = stack[-1]
            stack.append(i)

        maxArea = 0
        for i, h in enumerate(heights):
            maxArea = max(maxArea, ((postfix[i] - prefix[i] - 1) * h))
        return maxArea

        