class Solution:

    # @param A : list of integers

    # @return an integer

    def solve(self, A):

        seen={0:-1}

        prefix=ans=0

        for i in range(len(A)):

            prefix+=A[i]

            if prefix in seen:

                ans=max(ans,i-seen[prefix])

            else:

                seen[prefix]=i

        return ans