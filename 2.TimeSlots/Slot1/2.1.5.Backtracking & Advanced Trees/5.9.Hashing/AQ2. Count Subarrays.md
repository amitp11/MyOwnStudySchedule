class Solution:

    # @param A : list of integers

    # @return an integer

    def solve(self, A):

        MOD=10**9+7

        seen=set()

        left=ans=0

        for right in range(len(A)):

            while A[right] in seen:

                seen.remove(A[left])

                left+=1

            seen.add(A[right])

            ans+=right-left+1

            ans%=MOD

        return ans