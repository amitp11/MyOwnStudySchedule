class Solution:

    # @param A : list of integers

    # @param B : integer

    # @return an integer

    def solve(self, A, B):

        count=0

        for val in A:

            if val==B:

                count+=1

        return count