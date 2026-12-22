class Solution:

    # @param A : list of integers

    # @param B : integer

    # @return an integer

    def solve(self, A, B):

        n=len(A)

        cursm = sum(A[:B])

        minsm = cursm

        first = 0

        for i in range(B,n):

            cursm+= A[i]-A[i-B]

            if cursm<minsm:

                minsm=cursm

                first=i-B+1

        return first