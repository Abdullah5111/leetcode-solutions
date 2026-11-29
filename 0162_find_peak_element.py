"""
162. Find Peak Element  (Medium)

A peak element is strictly greater than its neighbors. Given an integer
array nums (adjacent values never equal), return the index of any peak.
Treat nums[-1] and nums[n] as -infinity. Must run in O(log n).

Approach: binary search on the slope — if nums[mid] < nums[mid + 1] we
are going uphill, so a peak must exist to the right; otherwise one
exists at mid or to its left. The range shrinks to a single peak.

Time:  O(log n)
Space: O(1)
"""

from typing import List


class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] < nums[mid + 1]:
                lo = mid + 1
            else:
                hi = mid
        return lo


def is_peak(nums: List[int], i: int) -> bool:
    left = nums[i - 1] if i > 0 else float("-inf")
    right = nums[i + 1] if i < len(nums) - 1 else float("-inf")
    return left < nums[i] > right


if __name__ == "__main__":
    assert Solution().findPeakElement([1, 2, 3, 1]) == 2
    for nums in ([1, 2, 1, 3, 5, 6, 4], [1], [1, 2], [2, 1], [5, 4, 3, 2, 1], [1, 2, 3, 4, 5], [3, 1, 3, 1, 3]):
        assert is_peak(nums, Solution().findPeakElement(nums))
    print("ok")
