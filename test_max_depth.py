"""
Unit Tests for Maximum Depth Solution

Normal cases: 4 tests
Edge cases: 4 tests
"""

import unittest
from max_depth import TreeNode, max_depth, max_depth_bfs, build_sample_tree


class TestNormalCases(unittest.TestCase):
    """Normal test cases for typical tree structures."""
    
    def test_balanced_tree_depth_3(self):
        """Balanced tree with depth 3."""
        root = TreeNode("Q1")
        root.left = TreeNode("Q2")
        root.right = TreeNode("Q3")
        root.left.left = TreeNode("P1")
        root.left.right = TreeNode("P2")
        root.right.left = TreeNode("P3")
        root.right.right = TreeNode("P4")
        
        self.assertEqual(max_depth(root), 3)
        self.assertEqual(max_depth_bfs(root), 3)
    
    def test_unbalanced_tree(self):
        """Unbalanced tree - left side deeper."""
        root = TreeNode("Q1")
        root.left = TreeNode("Q2")
        root.right = TreeNode("P3")
        root.left.left = TreeNode("Q3")
        root.left.left.left = TreeNode("P1")
        
        self.assertEqual(max_depth(root), 4)
        self.assertEqual(max_depth_bfs(root), 4)
    
    def test_sample_financial_tree(self):
        """Sample financial decision tree."""
        root = build_sample_tree()
        
        self.assertEqual(max_depth(root), 4)
        self.assertEqual(max_depth_bfs(root), 4)
    
    def test_depth_two(self):
        """Simple tree with root and two children."""
        root = TreeNode("Q1")
        root.left = TreeNode("P1")
        root.right = TreeNode("P2")
        
        self.assertEqual(max_depth(root), 2)
        self.assertEqual(max_depth_bfs(root), 2)


class TestEdgeCases(unittest.TestCase):
    """Edge test cases for boundary conditions."""
    
    def test_empty_tree(self):
        """Empty tree (null root) returns 0."""
        self.assertEqual(max_depth(None), 0)
        self.assertEqual(max_depth_bfs(None), 0)
    
    def test_single_node(self):
        """Single node tree returns 1."""
        root = TreeNode("Only Node")
        
        self.assertEqual(max_depth(root), 1)
        self.assertEqual(max_depth_bfs(root), 1)
    
    def test_left_skewed(self):
        """Left-skewed tree (linked list)."""
        root = TreeNode("Q1")
        root.left = TreeNode("Q2")
        root.left.left = TreeNode("Q3")
        root.left.left.left = TreeNode("Q4")
        root.left.left.left.left = TreeNode("P1")
        
        self.assertEqual(max_depth(root), 5)
        self.assertEqual(max_depth_bfs(root), 5)
    
    def test_right_skewed(self):
        """Right-skewed tree (linked list)."""
        root = TreeNode("Q1")
        root.right = TreeNode("Q2")
        root.right.right = TreeNode("Q3")
        root.right.right.right = TreeNode("P1")
        
        self.assertEqual(max_depth(root), 4)
        self.assertEqual(max_depth_bfs(root), 4)


if __name__ == "__main__":
    unittest.main(verbosity=2)