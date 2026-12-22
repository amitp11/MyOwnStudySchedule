class Solution:

    # @param A : integer

    # @return an integer

    def solve(self, A):

        power=1

        ans=0

        while A:

            if A&1:

                ans+=5**power

            power+=1

            A>>=1

        return ans