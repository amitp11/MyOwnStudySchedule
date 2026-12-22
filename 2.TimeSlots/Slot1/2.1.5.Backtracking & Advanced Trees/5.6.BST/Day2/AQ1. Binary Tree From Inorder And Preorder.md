# Definition for a  binary tree node

# class TreeNode:

#   def __init__(self, x):

#       self.val = x

#       self.left = None

#       self.right = None

  

class Solution:

    # @param A : list of integers

    # @param B : list of integers

    # @return the root node in the tree

    def buildTree(self, A, B):

        pos={}

        for i,val in enumerate(B):

            pos[val]=i

        idx=0

        def build(l,r):

            nonlocal idx

            if l>r:

                return None

            root_val=A[idx]

            idx+=1

            root=TreeNode(root_val)

            mid=pos[root_val]

            root.left=build(l,mid-1)

            root.right=build(mid+1,r)

            return root

        return build(0,len(B)-1)