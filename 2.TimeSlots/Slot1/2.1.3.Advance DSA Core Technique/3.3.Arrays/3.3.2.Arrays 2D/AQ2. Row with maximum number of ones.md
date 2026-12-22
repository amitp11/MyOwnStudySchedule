class Solution:

    # @param A : list of list of integers

    # @return an integer

    def solve(self, A):

        n=len(A)

        bestones=bestrow=0

        row=0

        col=n-1

        while row<n and col>=0:

            if A[row][col]==1:

                ones=n-col

                if ones>bestones:

                    bestones=ones

                    bestrow=row

                col-=1

            else:

                row+=1

        return bestrow