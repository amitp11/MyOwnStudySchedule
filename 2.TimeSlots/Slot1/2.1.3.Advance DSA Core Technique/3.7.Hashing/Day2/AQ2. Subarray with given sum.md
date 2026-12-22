class Solution:

    # @param A : list of integers

    # @param B : integer

    # @return a list of integers

    def solve(self, A, B):

        left=0

        cursm=0

        for right in range(len(A)):

            cursm+=A[right]

            while cursm>B and left<=right:

                cursm-=A[left]

                left+=1

            if cursm==B:

                return A[left:right+1]

        return [-1]