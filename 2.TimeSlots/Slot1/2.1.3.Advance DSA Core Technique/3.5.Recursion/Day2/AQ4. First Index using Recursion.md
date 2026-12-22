class Solution:

    # @param A : list of integers

    # @param B : integer

    # @return an integer

    def FirstIndex(self, A, B):

        def find(i):

            if i==len(A):

                return -1

            if A[i]==B:

                return i

            return find(i+1)

        return find(0)