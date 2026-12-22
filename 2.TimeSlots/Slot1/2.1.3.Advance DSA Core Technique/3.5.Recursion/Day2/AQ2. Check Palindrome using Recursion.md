class Solution:

    # @param A : string

    # @return an integer

    def solve(self, A):

        def check(l,r):

            if l>=r:

                return 1

            if A[l]!=A[r]:

                return 0

            return check(l+1,r-1)

        return check(0,len(A)-1)