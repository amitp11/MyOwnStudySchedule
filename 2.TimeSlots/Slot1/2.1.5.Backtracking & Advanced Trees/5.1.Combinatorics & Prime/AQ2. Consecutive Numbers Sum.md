class Solution:

    def solve(self, A):

        ans=0

        k=1

        while k*(k-1)//2<A:

            remaining = A-k*(k-1)//2

            if remaining%k==0:

                ans+=1

            k+=1

        return ans