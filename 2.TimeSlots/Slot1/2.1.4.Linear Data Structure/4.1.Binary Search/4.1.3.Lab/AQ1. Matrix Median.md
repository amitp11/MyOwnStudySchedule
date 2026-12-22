from bisect import bisect_right

  

class Solution:

    # @param A : list of list of integers

    # @return an integer

    def findMedian(self, A):

  

        n = len(A)

        m = len(A[0])

  

        low = min(row[0] for row in A)

        high = max(row[-1] for row in A)

  

        req = (n * m) // 2 + 1

  

        while low < high:

  

            mid = (low + high) // 2

  

            count = 0

  

            for row in A:

                count += bisect_right(row, mid)

  

            if count < req:

                low = mid + 1

            else:

                high = mid

  

        return low