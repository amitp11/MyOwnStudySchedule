# Definition for a  binary tree node

# class TreeNode:

#    def __init__(self, x):

#        self.val = x

#        self.left = None

#        self.right = None

import sys

sys.setrecursionlimit(200000)

from collections import deque

class Solution:

    # @param A : list of integers

    # @return the root node in the tree

    def solve(self, A):

        if not A or A[0] == -1:

            return None

        root = TreeNode(A[0])

        q = deque([root])

        i = 1

        while q and i < len(A):

            node = q.popleft()

            if i < len(A) and A[i] != -1:

                node.left = TreeNode(A[i])

                q.append(node.left)

            i += 1

            if i < len(A) and A[i] != -1:

                node.right = TreeNode(A[i])

                q.append(node.right)

            i += 1

        return root