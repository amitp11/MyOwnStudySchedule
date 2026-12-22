from collections import defaultdict

class Solution:

    # @param A : list of integers

    # @param B : integer

    # @return a list of integers

    def dNums(self, A, B):

        n=len(A)

        if B>n:

            return []

        freq=defaultdict(int)

        for i in range(B):

            freq[A[i]]+=1

        ans=[len(freq)]

        for i in range(B,n):

            outgoing = A[i-B]

            freq[outgoing]-=1

            if freq[outgoing]==0:

                del freq[outgoing]

            incoming=A[i]

            freq[incoming]+=1

            ans.append(len(freq))

        return ans