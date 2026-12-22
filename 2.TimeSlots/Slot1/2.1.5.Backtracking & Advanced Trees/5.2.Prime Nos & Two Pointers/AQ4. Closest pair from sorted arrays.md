class Solution:

    def solve(self, A, B, C):

        i = 0

        j = len(B) - 1

        bestdiff = float('inf')

        ans = [0, 0]

        while i < len(A) and j >= 0:

            currsum = A[i] + B[j]

            curdiff = abs(currsum - C)

            if curdiff < bestdiff:

                bestdiff = curdiff

                ans = [A[i], B[j]]

            elif curdiff == bestdiff:

                if A[i] < ans[0]:

                    ans = [A[i], B[j]]

                elif A[i] == ans[0] and B[j] < ans[1]:

                    ans = [A[i], B[j]]

            if currsum < C:

                i += 1

            else:

                j -= 1

        return ans