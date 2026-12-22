class Solution:

    # @param A : integer

    # @param B : long

    # @return an integer

    def solve(self, A, B):

        def kth(k):

            if k == 0:

                return 0

            if k % 2 == 0:

                return kth(k // 2)

            return 1 - kth(k // 2)

        return kth(B)