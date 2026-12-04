"""
326. Power of Three  (Easy)

Given an integer n, return true if it is a power of three, i.e. there
exists an integer x such that n == 3**x. Otherwise return false.

Approach: multiply up from 1 by 3 until we reach or pass n; n is a power
of three exactly when we land on it. Covers n == 1 (3**0) and any n <= 0
(the loop never runs and 1 != n).

Time:  O(log n)
Space: O(1)
"""


class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        x = 1
        while x < n:
            x *= 3
        return x == n


if __name__ == "__main__":
    assert Solution().isPowerOfThree(27) is True
    assert Solution().isPowerOfThree(0) is False
    assert Solution().isPowerOfThree(-1) is False
    assert Solution().isPowerOfThree(1) is True  # 3**0
    assert Solution().isPowerOfThree(3) is True
    assert Solution().isPowerOfThree(45) is False
    assert Solution().isPowerOfThree(3 ** 19) is True
    assert Solution().isPowerOfThree(3 ** 19 + 1) is False
    print("ok")
