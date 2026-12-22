class Solution:

    # @param A : string

    # @return a strings

    def solve(self, A):

  

        prec = {

            '+': 1,

            '-': 1,

            '*': 2,

            '/': 2,

            '^': 3

        }

  

        stack = []

        ans = []

  

        for ch in A:

  

            # Operand

            if ch.isalpha():

                ans.append(ch)

  

            # Opening bracket

            elif ch == '(':

                stack.append(ch)

  

            # Closing bracket

            elif ch == ')':

  

                while stack and stack[-1] != '(':

                    ans.append(stack.pop())

  

                stack.pop()  # remove '('

  

            # Operator

            else:

  

                while (stack and stack[-1] != '(' and

                       prec[stack[-1]] >= prec[ch]):

                    ans.append(stack.pop())

  

                stack.append(ch)

  

        while stack:

            ans.append(stack.pop())

  

        return ''.join(ans)