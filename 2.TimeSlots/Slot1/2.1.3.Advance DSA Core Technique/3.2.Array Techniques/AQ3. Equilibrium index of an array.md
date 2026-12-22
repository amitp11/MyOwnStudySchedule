class Solution:

    # @param A : list of integers

    # @return an integer

    def solve(self, A):

        total=sum(A)

        left=0

        for i,val in enumerate(A):

            right=total-left-A[i]

            if left==right:

                return i

            left+=val

        return -1