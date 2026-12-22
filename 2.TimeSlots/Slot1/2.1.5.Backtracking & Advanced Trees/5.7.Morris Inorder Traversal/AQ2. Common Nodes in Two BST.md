# Definition for a  binary tree node

# class TreeNode:

#    def __init__(self, x):

#        self.val = x

#        self.left = None

#        self.right = None

  

class Solution:

    # @param A : root node of tree

    # @param B : root node of tree

    # @return an integer

    def solve(self, A, B):

        MOD=10**9+7

        stack1=[]

        stack2=[]

        sumval=0

        while True:

            while A:

                stack1.append(A)

                A=A.left

            while B:

                stack2.append(B)

                B=B.left

            if not stack1 or not stack2:

                break

            node1=stack1[-1]

            node2=stack2[-1]

            if node1.val==node2.val:

                sumval=(sumval+node1.val)%MOD

                A=stack1.pop().right

                B=stack2.pop().right

            elif node1.val<node2.val:

                A=stack1.pop().right

            else:

                B=stack2.pop().right

        return sumval