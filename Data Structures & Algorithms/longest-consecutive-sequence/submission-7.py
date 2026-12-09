class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numbers = set(nums)
        count = 1
        maxCount = 0

        for num in numbers:
            if num - 1 not in numbers:
                while num + 1 in numbers:
                    num += 1
                    count += 1
                maxCount = max(maxCount, count)
            count = 1
        
        return maxCount
        