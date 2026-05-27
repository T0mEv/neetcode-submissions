class Solution:
    def trap(self, height: List[int]) -> int:
        leftTallest = height[0]
        rightTallest = height[-1]

        leftIndex = 0
        rightIndex = len(height)-1

        waterSum = 0

        while leftIndex < rightIndex:
            if leftTallest <= rightTallest:
                waterSum += leftTallest - height[leftIndex]
                
                leftIndex += 1
                if height[leftIndex] > leftTallest:
                    leftTallest = height[leftIndex]
            else:
                waterSum += rightTallest - height[rightIndex]
                
                rightIndex -= 1
                if height[rightIndex] > rightTallest:
                    rightTallest = height[rightIndex]


        return waterSum
                