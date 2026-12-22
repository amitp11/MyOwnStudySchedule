# Definition for a  binary tree node

# class TreeNode:

#    def __init__(self, x):

#        self.val = x

#        self.left = None

#        self.right = None

  

class Solution:

    # @param A : root node of tree

    # @return an integer

    def solve(self, A):

        self.valid = True

        def dfs(node):

            if not node:

                return 0

            if not node.left and not node.right:

                return node.val

            left_sum = dfs(node.left)

            right_sum = dfs(node.right)

            if node.val!=left_sum+right_sum:

                self.valid=False

            return left_sum+right_sum+node.val

        dfs(A)

        return 1 if self.valid else 0