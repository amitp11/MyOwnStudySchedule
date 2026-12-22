class Solution:

    # @param A : integer

    def solve(self, A):

        def rec(A):

            if A==0:

                return

            print(A,end=" ")

            return rec(A-1)

        rec(A)

        print()