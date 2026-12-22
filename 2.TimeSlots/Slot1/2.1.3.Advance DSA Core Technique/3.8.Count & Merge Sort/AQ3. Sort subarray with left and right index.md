class Solution:

    # @param A : list of integers

    # @param B : integer

    # @param C : integer

    # @return a list of integers

    def sortSubarray(self, A, B, C):

        A[B:C+1] = sorted(A[B:C+1])

        return A