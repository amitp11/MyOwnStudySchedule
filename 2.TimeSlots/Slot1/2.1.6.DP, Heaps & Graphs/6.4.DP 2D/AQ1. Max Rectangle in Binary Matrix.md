class Solution:

    # @param A : list of list of integers

    # @return an integer

    def maximalRectangle(self, A):

        if not A or not A[0]:

            return 0

  

        n, m = len(A), len(A[0])

        heights = [0] * m

        ans = 0

  

        for i in range(n):

            for j in range(m):

                if A[i][j] == 1:

                    heights[j] += 1

                else:

                    heights[j] = 0

  

            stack = []

  

            for j in range(m + 1):

                h = heights[j] if j < m else 0

  

                while stack and heights[stack[-1]] > h:

                    height = heights[stack.pop()]

                    width = j if not stack else j - stack[-1] - 1

                    ans = max(ans, height * width)

  

                stack.append(j)

  

        return ans