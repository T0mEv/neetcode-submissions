class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numDict = set()
        longest = 0
        
        for num in nums:
            numDict.add(num)
        
        for num in numDict:
            counter = 1
            if num-1 in numDict:
                continue
            
            while num+1 in numDict:
                counter += 1
                num += 1
            
            if counter > longest:
                longest = counter

        return longest