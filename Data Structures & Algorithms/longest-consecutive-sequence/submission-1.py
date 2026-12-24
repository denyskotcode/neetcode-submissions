class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        maximum = 0
        for i in nums_set:
            j = i
            sum = 0
            if i - 1 not in nums_set:
                while j in nums_set:
                    sum += 1
                    j += 1
            maximum = max(maximum, sum)
        return maximum   
        