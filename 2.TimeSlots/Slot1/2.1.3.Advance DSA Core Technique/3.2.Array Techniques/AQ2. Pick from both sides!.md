class Solution:

    # @param A : list of integers

    # @param B : integer

    # @return an integer

    def solve(self, A, B):

        prefix=[0]*(B+1)

        suffix=[0]*(B+1)

        n=len(A)

        ans=float('-inf')

        for i in range(1,B+1):

            prefix[i]=prefix[i-1]+A[i-1]

        for i in range(1,B+1):

            suffix[i]=suffix[i-1]+A[-i]

        for i in range(B+1):

            ans=max(ans,prefix[i]+suffix[B-i])

        return ans