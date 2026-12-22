class Solution:

    # @param A : list of integers

    # @return an integer

    def getMax(self, A):

        def find_max(n):

            if n==len(A)-1:

                return A[n]

            return max(A[n],find_max(n+1))

        return find_max(0)