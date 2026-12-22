class Solution:

    def solve(self, A):

  

        ans = []

  

        first = second = third = 0

  

        for i, x in enumerate(A):

  

            if x >= first:

                third = second

                second = first

                first = x

  

            elif x >= second:

                third = second

                second = x

  

            elif x >= third:

                third = x

  

            if i < 2:

                ans.append(-1)

            else:

                ans.append(first * second * third)

  

        return ans