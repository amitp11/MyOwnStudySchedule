from collections import deque

class Solution:

    # @param A : integer

    # @return a list of integers

    def solve(self, A):

        q=deque()

        q.append("1")

        q.append("2")

        q.append("3")

        ans=[]

        while len(ans)<A:

            val=q.popleft()

            ans.append(int(val))

            q.append(val+"1")

            q.append(val+"2")

            q.append(val+"3")

        return ans