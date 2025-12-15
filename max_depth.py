"""
Financial Decision Tree - Maximum Depth Solution

Finds the maximum depth of a binary decision tree used for
financial product recommendations.

Time Complexity: O(n) - visits each node once
Space Complexity: O(h) - recursion stack, h = tree height
"""

from collections import deque
from typing import Optional


class TreeNode:
    """Node in the financial decision tree."""
    
    def __init__(self, val: str = "", left: 'TreeNode' = None, right: 'TreeNode' = None):
        self.val = val
        self.left = left   # "No" path
        self.right = right  # "Yes" path


def max_depth(root: Optional[TreeNode]) -> int:
    """
    Find maximum depth using recursive DFS.
    
    Args:
        root: Root node of decision tree
    Returns:
        Maximum depth (number of nodes on longest path)
    """
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


def max_depth_bfs(root: Optional[TreeNode]) -> int:
    """Find maximum depth using iterative BFS (level-order)."""
    if root is None:
        return 0
    
    queue = deque([root])
    depth = 0
    
    while queue:
        depth += 1
        for _ in range(len(queue)):
            node = queue.popleft()
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    
    return depth


def build_sample_tree() -> TreeNode:
    """Build sample financial decision tree (depth=4)."""
    root = TreeNode("Looking for financing or investment?")
    
    root.left = TreeNode("Short-term or long-term financing?")
    root.right = TreeNode("High risk tolerance?")
    
    root.left.left = TreeNode("Business or personal?")
    root.left.right = TreeNode("Property purchase?")
    root.right.left = TreeNode("Recommend: Bonds")
    root.right.right = TreeNode("Diversified portfolio?")
    
    root.left.left.left = TreeNode("Recommend: Personal Loan")
    root.left.left.right = TreeNode("Recommend: Business Credit")
    root.left.right.left = TreeNode("Recommend: Mortgage")
    root.left.right.right = TreeNode("Recommend: Auto Loan")
    root.right.right.left = TreeNode("Recommend: Index Funds")
    root.right.right.right = TreeNode("Recommend: Stocks")
    
    return root


if __name__ == "__main__":
    tree = build_sample_tree()
    print(f"Maximum Depth: {max_depth(tree)}")
    print(f"Max questions a customer faces: {max_depth(tree)}")