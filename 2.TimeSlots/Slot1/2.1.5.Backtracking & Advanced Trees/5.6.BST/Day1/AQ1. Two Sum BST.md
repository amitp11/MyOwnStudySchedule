# Definition for a  binary tree node

# class TreeNode:

#   def __init__(self, x):

#       self.val = x

#       self.left = None

#       self.right = None

  

class Solution:

    def t2Sum(self, A, B):

        seen = set()

        stack = [A]

        while stack:

            node = stack.pop()

            if not node:

                continue

            if B - node.val in seen:

                return 1

            seen.add(node.val)

            stack.append(node.left)

            stack.append(node.right)

        return 0