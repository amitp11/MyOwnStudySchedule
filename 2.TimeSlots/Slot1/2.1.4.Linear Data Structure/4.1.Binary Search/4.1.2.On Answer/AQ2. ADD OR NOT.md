class Solution:

    # @param A : list of integers

    # @param B : integer

    # @return a list of integers

    def solve(self, A, B):

  

        A.sort()

  

        left = 0

        window_sum = 0

  

        best_freq = 1

        best_num = A[0]

  

        for right in range(len(A)):

            window_sum += A[right]

  

            while A[right] * (right - left + 1) - window_sum > B:

                window_sum -= A[left]

                left += 1

  

            freq = right - left + 1

  

            if freq > best_freq:

                best_freq = freq

                best_num = A[right]

  

        return [best_freq, best_num]