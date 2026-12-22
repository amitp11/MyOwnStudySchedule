class Solution:

    # @param A : list of integers

    # @param B : integer

    # @return an integer

    def SubsetSum(self, A, B):

        n=len(A)

        for mask in range(1<<n):

            s=0

            for i in range(n):

                if mask & (1<<i):

                    s+=A[i]

            if s==B:

                return 1

        return 0