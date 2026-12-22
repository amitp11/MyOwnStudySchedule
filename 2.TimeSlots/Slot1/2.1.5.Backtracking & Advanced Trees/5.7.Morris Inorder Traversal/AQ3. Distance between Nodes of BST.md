# Definition for a  binary tree node

# class TreeNode:

#    def __init__(self, x):

#        self.val = x

#        self.left = None

#        self.right = None

  

class Solution:

    # @param A : root node of tree

    # @param B : integer

    # @param C : integer

    # @return an integer

    def solve(self, A, B, C):

        lca=A

        while lca:

            if B<lca.val and C<lca.val:

                lca=lca.left

            elif B>lca.val and C>lca.val:

                lca=lca.right

            else:

                break

        def distance(node,target):

            count=0

            while node.val!=target:

                if target<node.val:

                    node=node.left

                else:

                    node=node.right

                count+=1

            return count

        return distance(lca,B)+distance(lca,C)