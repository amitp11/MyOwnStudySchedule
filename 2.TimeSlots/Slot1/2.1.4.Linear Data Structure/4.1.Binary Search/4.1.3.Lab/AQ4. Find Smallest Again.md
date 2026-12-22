class Solution:

    # @param A : list of integers

    # @param B : integer

    # @return an integer

    def solve(self, A, B):

  

        A.sort()

        n = len(A)

  

        def count_le(limit):

  

            count = 0

  

            for i in range(n - 2):

  

                l = i + 1

                r = n - 1

  

                while l < r:

  

                    s = A[i] + A[l] + A[r]

  

                    if s <= limit:

                        count += (r - l)

                        l += 1

                    else:

                        r -= 1

  

            return count

  

        low = A[0] + A[1] + A[2]

        high = A[-1] + A[-2] + A[-3]

  

        while low < high:

  

            mid = (low + high) // 2

  

            if count_le(mid) >= B:

                high = mid

            else:

                low = mid + 1

  

        return low