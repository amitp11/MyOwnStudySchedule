class Solution:

    # @param A : list of integers

    # @return an integer

    def solve(self, A):

        maxim = max(A)

        total=0

        for val in A:

            total+=(maxim-val)

        return total