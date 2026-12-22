class Solution:

  

    def largestHistogram(self, heights):

  

        stack = []

        ans = 0

        n = len(heights)

  

        for i in range(n + 1):

  

            curr = 0 if i == n else heights[i]

  

            while stack and heights[stack[-1]] > curr:

  

                h = heights[stack.pop()]

  

                if not stack:

                    width = i

                else:

                    width = i - stack[-1] - 1

  

                ans = max(ans, h * width)

  

            stack.append(i)

  

        return ans

  

    # @param A : list of list of integers

    # @return an integer

    def maximalRectangle(self, A):

  

        if not A:

            return 0

  

        n = len(A)

        m = len(A[0])

  

        heights = [0] * m

        ans = 0

  

        for i in range(n):

  

            for j in range(m):

  

                if A[i][j] == 1:

                    heights[j] += 1

                else:

                    heights[j] = 0

  

            ans = max(ans, self.largestHistogram(heights))

  

        return ans