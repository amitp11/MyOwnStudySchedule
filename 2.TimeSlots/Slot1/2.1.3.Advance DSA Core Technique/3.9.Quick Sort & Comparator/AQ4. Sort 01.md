class Solution:

    # @param A : list of integers

    # @return a list of integers

    def sort01(self, A):

        zeros = 0

  

        for num in A:

            if num == 0:

                zeros += 1

  

        for i in range(len(A)):

            if i < zeros:

                A[i] = 0

            else:

                A[i] = 1

  

        return A