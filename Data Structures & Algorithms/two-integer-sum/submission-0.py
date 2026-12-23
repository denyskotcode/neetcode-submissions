class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = dict()
        for i, num in enumerate(nums):
            search = target - num
            if search in seen:
                return [seen[search], i]
            seen[num] = i

            