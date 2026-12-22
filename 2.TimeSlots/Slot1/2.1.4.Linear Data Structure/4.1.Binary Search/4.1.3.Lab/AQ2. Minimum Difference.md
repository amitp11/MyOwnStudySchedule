class Solution:

    # @param A : integer

    # @param B : integer

    # @param C : list of list of integers

    # @return an integer

    def solve(self, A, B, C):

  

        for i in range(A):

            C[i].sort()

  

        ans = float('inf')

  

        for r in range(A - 1):

  

            row1 = C[r]

            row2 = C[r + 1]

  

            i = j = 0

  

            while i < B and j < B:

  

                ans = min(ans, abs(row1[i] - row2[j]))

  

                if row1[i] < row2[j]:

                    i += 1

                else:

                    j += 1

  

        return ans