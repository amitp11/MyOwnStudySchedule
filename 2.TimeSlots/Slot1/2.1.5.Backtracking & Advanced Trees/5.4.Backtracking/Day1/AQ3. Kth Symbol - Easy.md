class Solution:

    # @param A : integer

    # @param B : integer

    # @return an integer

    def solve(self, A, B):

        def kth(n, k):

            if n == 1:

                return 0

            parent = kth(n - 1, k // 2)

            if k % 2 == 0:

                return parent

            return 1 - parent

        return kth(A, B)