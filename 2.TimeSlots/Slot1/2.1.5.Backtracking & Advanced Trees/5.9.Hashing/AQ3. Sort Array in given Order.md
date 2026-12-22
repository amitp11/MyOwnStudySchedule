class Solution:

    # @param A : list of integers

    # @param B : list of integers

    # @return a list of integers

    def solve(self, A, B):

        freq={}

        for num in A:

            freq[num]=freq.get(num,0)+1

        ans=[]

        for num in B:

            if num in freq:

                ans.extend([num]*freq[num])

                del freq[num]

        remaining=[]

        for num,count in freq.items():

            remaining.extend([num]*count)

        remaining.sort()

        return ans+remaining