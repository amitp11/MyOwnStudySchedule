class Solution:

    # @param A : list of integers

    # @return a list of integers

    def solve(self, A):

  

        temp = []

  

        while A:

  

            x = A.pop()

  

            while temp and temp[-1] > x:

                A.append(temp.pop())

  

            temp.append(x)

  

        return temp