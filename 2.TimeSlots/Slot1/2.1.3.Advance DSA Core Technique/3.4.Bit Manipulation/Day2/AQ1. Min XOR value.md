class Solution:

    # @param A : list of integers

    # @return an integer

    def findMinXor(self, A):

        ans=float('inf')

        A.sort()

        for i in range(len(A)-1):

            ans=min(ans,A[i]^A[i+1])

        return ans