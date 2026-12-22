class Solution:

    # @param A : string

    # @return an integer

    def braces(self, A):

  

        stack = []

  

        for ch in A:

  

            if ch == ')':

  

                found_operator = False

  

                while stack and stack[-1] != '(':

  

                    if stack[-1] in "+-*/":

                        found_operator = True

  

                    stack.pop()

  

                stack.pop()  # remove '('

  

                if not found_operator:

                    return 1

  

            elif ch in "()+-*/":

                stack.append(ch)

  

        return 0