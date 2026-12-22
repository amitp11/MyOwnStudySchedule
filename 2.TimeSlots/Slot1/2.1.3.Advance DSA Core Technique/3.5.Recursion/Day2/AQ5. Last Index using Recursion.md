class Solution:

    # @param A : list of integers

    # @param B : integer

    # @return an integer

    def LastIndex(self, A, B):

        def solve(i):

            if i==len(A):

                return -1

            ans=solve(i+1)

            if ans!=-1:

                return ans

            if A[i]==B:

                return i

            return -1

        return solve(0)