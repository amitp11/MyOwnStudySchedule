class Solution:

    def solve(self, A):

        max_value = 0

        chunks = 0

  

        for i in range(len(A)):

            max_value = max(max_value, A[i])

  

            if max_value == i:

                chunks += 1

  

        return chunks