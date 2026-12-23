from typing import List
from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = defaultdict(int)
        for num in nums:
            res[num] += 1
        bucket = []
        for _ in range(len(nums)+1):
            bucket.append([])
        
        for num,freq in res.items():
            bucket[freq].append(num)

        answer = []
        for nums in reversed(bucket):
            for num in nums:
                answer.append(num)
                if k == len(answer):
                    return answer
         