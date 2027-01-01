"""
657. Robot Return to Origin  (Easy)

A robot starts at (0, 0) on a 2D plane. Given a string of moves made of
'R', 'L', 'U' and 'D', return true if the robot ends back at the origin
after all of them.

Approach: track the x and y position while replaying the moves; the
robot is home exactly when both end at 0.

Time:  O(n)
Space: O(1)
"""


class Solution:
    def judgeCircle(self, moves: str) -> bool:
        x = 0
        y = 0
        for m in moves:
            if m == 'L':
                x -= 1
            elif m == 'R':
                x += 1
            elif m == 'D':
                y -= 1
            else:
                y += 1
        return x == 0 and y == 0


if __name__ == "__main__":
    assert Solution().judgeCircle("UD") is True
    assert Solution().judgeCircle("LL") is False
    assert Solution().judgeCircle("RRDDLLUU") is True
    assert Solution().judgeCircle("RU") is False  # diagonal away
    assert Solution().judgeCircle("LDRRLRUULR") is False
    assert Solution().judgeCircle("") is True
    print("ok")
