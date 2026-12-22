class Solution:

    # @param A : list of integers

    # @return an integer

    def solve(self, A):

        maxim=max(A)

        count=0

        for val in A:

            if val<maxim:

                count+=1

        return count