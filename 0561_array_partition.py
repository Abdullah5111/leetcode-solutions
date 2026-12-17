"""
561. Array Partition  (Easy)

Given an integer array nums of 2n integers, group them into n pairs
(a1, b1), ..., (an, bn) so that the sum of min(ai, bi) over all pairs is
as large as possible. Return that maximum sum.

Approach: sort, then pair neighbours. Each pair's smaller value is then
at an even index, and pairing neighbours wastes as little as possible of
each larger value, so the answer is the sum of every other element.

Time:  O(n log n)
Space: O(1) extra (in-place sort)
"""

from typing import List


class Solution:
    def arrayPairSum(self, nums: List[int]) -> int:
        nums.sort()
        return sum(nums[::2])


if __name__ == "__main__":
    assert Solution().arrayPairSum([1, 4, 3, 2]) == 4
    assert Solution().arrayPairSum([6, 2, 6, 5, 1, 2]) == 9
    assert Solution().arrayPairSum([7, 3]) == 3
    assert Solution().arrayPairSum([-1, -5, 2, 0]) == -5 + 0
    assert Solution().arrayPairSum([4, 4, 4, 4]) == 8
    print("ok")
