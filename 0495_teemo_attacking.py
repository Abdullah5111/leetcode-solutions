"""
495. Teemo Attacking  (Easy)

Teemo attacks Ashe at the (non-decreasing) times in timeSeries. Each
attack poisons Ashe for duration seconds: an attack at time t covers
[t, t + duration - 1]. An attack before the poison wears off resets the
timer instead of stacking. Return the total number of seconds poisoned.

Approach: each attack contributes the time until the next attack, capped
at duration (a later attack cuts the current one short). The last attack
always contributes a full duration.

Time:  O(n)
Space: O(1)
"""

from typing import List


class Solution:
    def findPoisonedDuration(self, timeSeries: List[int], duration: int) -> int:
        ans = duration
        for i in range(1, len(timeSeries)):
            ans += min(timeSeries[i] - timeSeries[i - 1], duration)
        return ans


if __name__ == "__main__":
    assert Solution().findPoisonedDuration([1, 4], 2) == 4
    assert Solution().findPoisonedDuration([1, 2], 2) == 3  # second attack resets the timer
    assert Solution().findPoisonedDuration([5], 3) == 3
    assert Solution().findPoisonedDuration([1, 1, 1], 4) == 4  # same-second attacks overlap fully
    assert Solution().findPoisonedDuration([0, 10, 11], 0) == 0  # zero-length poison
    assert Solution().findPoisonedDuration([1, 3, 10], 3) == 8  # 2 (cut short) + 3 + 3
    print("ok")
