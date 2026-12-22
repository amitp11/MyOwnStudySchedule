class Solution:

    # @param A : list of list of integers

    # @param B : integer

    # @return an integer

    def searchMatrix(self, A, B):

        n=len(A)

        m=len(A[0])

        low,high=0,n*m-1

        while low<=high:

            mid=(low+high)//2

            row=mid//m

            col=mid%m

            val=A[row][col]

            if val==B:

                return 1

            elif val<B:

                low=mid+1

            else:

                high=mid-1

        return 0