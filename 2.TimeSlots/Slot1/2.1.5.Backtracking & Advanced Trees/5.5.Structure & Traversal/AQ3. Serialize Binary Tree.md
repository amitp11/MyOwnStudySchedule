# Definition for a  binary tree node

# class TreeNode:

#    def __init__(self, x):

#        self.val = x

#        self.left = None

#        self.right = None

from collections import deque

class Solution:

    # @param A : root node of tree

    # @return a list of integers

    def solve(self, A):

        q=deque([A])

        ans=[]

        while q:

            node=q.popleft()

            if node is None:

                ans.append(-1)

            else:

                ans.append(node.val)

                q.append(node.left)

                q.append(node.right)

        return ans