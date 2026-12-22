class Solution:

    # @param A : list of integers

    # @param B : integer

    # @return an integer

    def solve(self, A, B):

        MOD = 1000000007

        n=len(A)

        left=0

        right=n-1

        ans=0

        while left<=right:

            if A[left]*A[right]<B:

                ans+=2*(right-left)+1

                ans%=MOD

                left+=1

            else:

                right-=1

        return ans