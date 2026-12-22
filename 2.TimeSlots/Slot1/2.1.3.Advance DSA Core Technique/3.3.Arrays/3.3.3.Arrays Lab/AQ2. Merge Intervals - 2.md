class Solution:

    # @param A : list of list of integers

    # @param B : list of integers

    # @return a list of list of integers

    def insert(self, A, B):

        res = []

        i = 0

        n = len(A)

  

        while i < n and A[i][1] < B[0]:

            res.append(A[i])

            i += 1

  

        while i < n and A[i][0] <= B[1]:

            B[0] = min(B[0], A[i][0])

            B[1] = max(B[1], A[i][1])

            i += 1

  

        res.append(B)

  

        while i < n:

            res.append(A[i])

            i += 1

  

        return res