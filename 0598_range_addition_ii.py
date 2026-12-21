"""
598. Range Addition II  (Easy)

Start with an m x n matrix of zeros. Each operation [a, b] adds 1 to
every cell M[x][y] with 0 <= x < a and 0 <= y < b. After all operations,
return how many cells hold the maximum value.

Approach: every operation covers the top-left corner, so the cells hit
by all of them form the rectangle min(a) x min(b). With no operations
every cell is 0, so all m * n cells tie for the maximum.

Time:  O(k) for k operations
Space: O(1)
"""

from typing import List


class Solution:
    def maxCount(self, m: int, n: int, ops: List[List[int]]) -> int:
        if not ops:
            return m * n
        return min(a for a, _ in ops) * min(b for _, b in ops)


if __name__ == "__main__":
    assert Solution().maxCount(3, 3, [[2, 2], [3, 3]]) == 4
    assert Solution().maxCount(3, 3, [[2, 2], [3, 3], [3, 3], [3, 3], [2, 2], [3, 3], [3, 3], [3, 3], [2, 2], [3, 3], [3, 3], [3, 3]]) == 4
    assert Solution().maxCount(3, 3, []) == 9  # no ops: every cell ties at 0
    assert Solution().maxCount(4, 5, [[4, 1], [1, 5]]) == 1  # only the corner gets both
    assert Solution().maxCount(2, 2, [[2, 2]]) == 4
    print("ok")
