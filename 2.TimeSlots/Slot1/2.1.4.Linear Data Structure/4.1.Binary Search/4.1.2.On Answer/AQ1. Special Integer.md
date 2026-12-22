class Solution:

    # @param A : list of integers

    # @param B : integer

    # @return an integer

    def solve(self, A, B):

  

        n = len(A)

  

        def valid(k):

            curr = sum(A[:k])

  

            if curr > B:

                return False

  

            for i in range(k, n):

                curr += A[i]

                curr -= A[i - k]

  

                if curr > B:

                    return False

  

            return True

  

        low = 1

        high = n

        ans = 0

  

        while low <= high:

            mid = (low + high) // 2

  

            if valid(mid):

                ans = mid

                low = mid + 1

            else:

                high = mid - 1

  

        return ans