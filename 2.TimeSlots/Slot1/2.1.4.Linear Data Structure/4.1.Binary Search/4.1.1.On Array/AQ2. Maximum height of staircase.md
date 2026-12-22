class Solution:

    # @param A : integer

    # @return an integer

    def solve(self, A):

        low,high=0,A

        ans=0

        while low<=high:

            mid=(low+high)//2

            block=mid*(mid+1)//2

            if block<=A:

                ans=mid

                low=mid+1

            else:

                high=mid-1

        return ans