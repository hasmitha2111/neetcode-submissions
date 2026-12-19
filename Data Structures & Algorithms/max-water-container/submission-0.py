class Solution:
    def maxArea(self, heights: List[int]) -> int:
        Max = 0
        left = 0
        right = len(heights) - 1
        while (left < right):
             width = right - left
             area = min(heights[left],heights[right]) * width
             Max = max(Max,area)
             if heights[left] < heights[right]:
                left += 1
             else:
                right -= 1
        return Max