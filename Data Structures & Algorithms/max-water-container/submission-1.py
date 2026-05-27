class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxVolume = 0

        left, right = 0, len(heights)-1

        while left < right:
            volume = min(heights[left], heights[right])*abs(left-right)
            if volume > maxVolume:
                maxVolume = volume
            
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1

        return maxVolume

