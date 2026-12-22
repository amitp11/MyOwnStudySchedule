class Solution:

    # @param A : long

    # @param B : integer

     # @return an long

    def solve(self, A, B):

        mask = (1<<B)-1

        return A&~mask