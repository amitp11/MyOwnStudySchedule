class Solution:

    # @param A : integer

    # @return an integer

    def solve(self, A):

        count=0

        while A:

            A&=(A-1)

            count+=1

        return count