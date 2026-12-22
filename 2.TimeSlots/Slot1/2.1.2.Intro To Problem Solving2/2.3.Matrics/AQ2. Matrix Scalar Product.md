class Solution:

    # @param A : list of list of integers

    # @param B : integer

    # @return a list of list of integers

    def solve(self, A, B):

        rows=len(A)

        col=len(A[0])

        result=[[0]*col for _ in range(rows)]

        for i in range(rows):

            for j in range(col):

                result[i][j]=A[i][j]*B

        return result