from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        vals = sorted(nums)
        ans = max(vals[-1] * vals[-2] * vals[-3], vals[0] * vals[1] * vals[-1])

        cand_pairs = [
            vals[-1] * vals[-2],
            vals[0] * vals[1],
            vals[0] * vals[-1],
        ]
        for pair in cand_pairs:
            ans = max(ans, pair * 100000, pair * -100000)

        return ans