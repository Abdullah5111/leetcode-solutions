"""
739. Daily Temperatures  (Medium)

Given an array of daily temperatures, return an array answer where
answer[i] is the number of days after day i until a warmer temperature.
If there is no future warmer day, answer[i] is 0.

Approach: monotonic stack of indices whose warmer day hasn't been found
yet (temperatures decreasing from bottom to top). Each new day pops every
colder day below it and fills in their wait; each index is pushed and
popped at most once.

Time:  O(n)
Space: O(n)
"""

from typing import List


class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        answer = [0] * len(temperatures)
        stack = []
        for i, t in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < t:
                j = stack.pop()
                answer[j] = i - j
            stack.append(i)
        return answer


if __name__ == "__main__":
    assert Solution().dailyTemperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert Solution().dailyTemperatures([30, 40, 50, 60]) == [1, 1, 1, 0]
    assert Solution().dailyTemperatures([30, 60, 90]) == [1, 1, 0]
    assert Solution().dailyTemperatures([50, 40, 30]) == [0, 0, 0]  # never warmer
    assert Solution().dailyTemperatures([70, 70, 71]) == [2, 1, 0]  # equal isn't warmer
    print("ok")
