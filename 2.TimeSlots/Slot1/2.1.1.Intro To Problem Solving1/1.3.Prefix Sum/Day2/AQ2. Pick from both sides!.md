class Solution:

    # @param A : list of integers

    # @param B : integer

    # @return an integer

    def solve(self, A, B):

        n=len(A)

        prefix=[0]*(n+1)

        for i in range(n):

            prefix[i+1]=prefix[i]+A[i]

        suffix=[0]*(n+1)

        for i in range(n-1,-1,-1):

            suffix[n-i]=suffix[n-i-1]+A[i]

        max_sum=float('-inf')

        for k in range(B+1):

            curr=prefix[k]+suffix[B-k]

            max_sum=max(max_sum,curr)

        return max_sum