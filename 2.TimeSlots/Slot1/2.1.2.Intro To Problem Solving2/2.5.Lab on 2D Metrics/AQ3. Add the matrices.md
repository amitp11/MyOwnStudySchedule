class Solution:

    # @param A : list of list of integers

    # @param B : list of list of integers

    # @return a list of list of integers

    def solve(self, A, B):

        n = len(A)

        m = len(A[0])

  

        result = [[0] * m for _ in range(n)]

  

        for i in range(n):

            for j in range(m):

                result[i][j] = A[i][j] + B[i][j]

  

        return result