"""
404. Sum of Left Leaves  (Easy)

Given the root of a binary tree, return the sum of all left leaves. A
leaf is a node with no children; a left leaf is a leaf that is the left
child of another node.

Approach: recursive DFS. At each node, if its left child is a leaf, add
that child's value; then recurse into both children and add their sums.

Time:  O(n)
Space: O(h) recursion depth
"""

from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def helper(self, nd):
        x = 0
        if nd.left and not nd.left.left and not nd.left.right:
            x += nd.left.val
        if nd.left:
            x += self.helper(nd.left)
        if nd.right:
            x += self.helper(nd.right)
        return x

    def sumOfLeftLeaves(self, root: Optional[TreeNode]) -> int:
        return self.helper(root)


def build(values):
    """Build a tree from a LeetCode-style level-order list (None = missing)."""
    if not values:
        return None
    nodes = [TreeNode(v) if v is not None else None for v in values]
    kids = iter(nodes[1:])
    for node in nodes:
        if node:
            node.left = next(kids, None)
            node.right = next(kids, None)
    return nodes[0]


if __name__ == "__main__":
    assert Solution().sumOfLeftLeaves(build([3, 9, 20, None, None, 15, 7])) == 24
    assert Solution().sumOfLeftLeaves(build([1])) == 0  # root alone isn't a left leaf
    assert Solution().sumOfLeftLeaves(build([1, 2, 3, 4, 5])) == 4
    assert Solution().sumOfLeftLeaves(build([1, None, 2, 3])) == 3  # left leaf under a right child
    assert Solution().sumOfLeftLeaves(build([1, 2, None, None, 3])) == 0  # only a right leaf
    print("ok")
