from typing import List
from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = defaultdict(int)
        for i, num in enumerate(nums):
            res[num] += 1
        sotred_key = sorted(res, key = res.get, reverse=True)
        return sotred_key[:k]