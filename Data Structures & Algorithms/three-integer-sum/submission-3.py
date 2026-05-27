class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        left, right = 0, len(nums)-1
        index = 0

        results = []

        for base in nums:
            while left < right:
                if left == index:
                    left += 1
                elif right == index:
                    right -= 1

                if (nums[left] + nums[right]) > -base:
                    right -= 1
                elif (nums[left] + nums[right]) < -base:
                    left += 1
                else:
                    solution = [base, nums[left], nums[right]]
                    solution.sort()
                    if solution not in results:
                        results.append(solution)
                    left += 1
            index += 1
            left, right = index, len(nums)-1
    
        return results
                
                

                


