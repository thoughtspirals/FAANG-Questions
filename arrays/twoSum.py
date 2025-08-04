class Solution(object):
    def twoSum(self, nums, target):
      
        num_map = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in num_map:
                return [num_map[complement], i]
            num_map[num] = i 
        return []  

# Example usage:
nums = [99, 8, 1, 9]
target = 9
solution = Solution()
print(solution.twoSum(nums, target))  # Output: [0, 1]
