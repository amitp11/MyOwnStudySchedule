class Solution:

    # @param A : list of integers

    # @return an integer

    def solve(self, A):

        A.sort()

        diff=A[1]-A[0]

        for i in range(2,len(A)):

            if A[i]-A[i-1]!=diff:

                return 0

        return 1