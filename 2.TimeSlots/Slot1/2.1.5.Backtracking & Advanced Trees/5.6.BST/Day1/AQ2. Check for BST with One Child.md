class Solution:

    def solve(self, A):

  

        mn = float('-inf')

        mx = float('inf')

  

        for i in range(len(A) - 1):

  

            if A[i + 1] < A[i]:

                mx = A[i]

            else:

                mn = A[i]

  

            if not (mn < A[i + 1] < mx):

                return "NO"

  

        return "YES"