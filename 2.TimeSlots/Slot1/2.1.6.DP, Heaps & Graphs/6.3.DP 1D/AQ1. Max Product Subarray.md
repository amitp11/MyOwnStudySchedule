class Solution:

    # @param A : tuple of integers

    # @return an integer

    def maxProduct(self, A):

        max_prod = min_prod = ans = A[0]

  

        for i in range(1, len(A)):

            if A[i] < 0:

                max_prod, min_prod = min_prod, max_prod

  

            max_prod = max(A[i], max_prod * A[i])

            min_prod = min(A[i], min_prod * A[i])

  

            ans = max(ans, max_prod)

  

        return ans