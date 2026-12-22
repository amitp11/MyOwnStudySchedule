class Solution:

    # @param A : tuple of integers

    # @return an integer

    def trap(self, A):

        n=len(A)

        leftmax=rightmax=0

        left,right=0,n-1

        water=0

        while left<=right:

            if A[left]<=A[right]:

                if A[left]<leftmax:

                    water+=leftmax-A[left]

                else:

                    leftmax=A[left]

                left+=1

            else:

                if A[right]<rightmax:

                    water+=rightmax-A[right]

                else:

                    rightmax=A[right]

                right-=1

        return water