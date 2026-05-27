class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefixList = self._setupPrefixValues(nums)
        suffixList = self._setupSuffixValues(nums)

        productList = []

        for prefix, suffix in zip(prefixList, suffixList):
            productList.append(prefix * suffix)
        
        return productList
        

    
    def _setupPrefixValues(self, nums: List[int]) -> List[int]:
        prefixList = [1]
        rollingCount = 1
        for i in nums:
            rollingCount = rollingCount * i
            prefixList.append(rollingCount)
        prefixList.pop()

        return prefixList


    
    def _setupSuffixValues(self, nums: List[int]) -> List[int]:
        suffixList = [1]
        rollingCount = 1
        for i in nums[::-1]:
            rollingCount = rollingCount * i
            suffixList.append(rollingCount)
        suffixList.pop()
        suffixList.reverse()

        return suffixList