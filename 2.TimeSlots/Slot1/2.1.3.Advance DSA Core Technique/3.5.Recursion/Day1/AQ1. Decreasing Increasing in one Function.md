class Solution:

    # @param A : integer

    def DecThenInc(self, A):

        def rec(A):

            if A==0:

                return

            print(A,end=" ")

            rec(A-1)

            print(A,end=" ")

        rec(A)

        print()