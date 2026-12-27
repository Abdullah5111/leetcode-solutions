"""
643. Maximum Average Subarray I  (Easy)

Given an integer array nums and an integer k, find the contiguous
subarray of length k with the maximum average value and return that
average.

Approach: sliding window. Keep the sum of the current k elements; each
step adds the element entering on the right and drops the one leaving on
the left. Track the best sum and divide by k once at the end, so the
arithmetic stays in exact integers until the last step.

Time:  O(n)
Space: O(1)
"""

from typing import List


class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        window = best = sum(nums[:k])
        for i in range(k, len(nums)):
            window += nums[i] - nums[i - k]
            best = max(best, window)
        return best / k


if __name__ == "__main__":
    assert Solution().findMaxAverage([1, 12, -5, -6, 50, 3], 4) == 12.75
    assert Solution().findMaxAverage([5], 1) == 5.0
    assert Solution().findMaxAverage([-1, -2, -3], 1) == -1.0
    assert Solution().findMaxAverage([4, 2, 1, 3, 3], 2) == 3.0
    assert Solution().findMaxAverage([0, 4, 0, 3, 2], 5) == 1.8  # window is the whole array
    print("ok")
