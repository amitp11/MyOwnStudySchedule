from collections import deque

class Solution:

    # @param A : list of integers

    # @param B : integer

    # @return an integer

    def solve(self, A, B):

        n=len(A)

        MOD=10**9+7

        maxdq=deque()

        mindq=deque()

        ans=0

        for i in range(n):

            while maxdq and maxdq[0]<=i-B:

                maxdq.popleft()

            while mindq and mindq[0]<=i-B:

                mindq.popleft()

            while maxdq and A[maxdq[-1]]<=A[i]:

                maxdq.pop()

            maxdq.append(i)

            while mindq and A[mindq[-1]]>=A[i]:

                mindq.pop()

            mindq.append(i)

            if i>=B-1:

                ans=(ans+A[maxdq[0]]+A[mindq[0]])%MOD

        return ans