class Solution:

    def get_signs(self, s):

  

        sign = [0] * 26

  

        stack = [1]

        curr_sign = 1

  

        i = 0

  

        while i < len(s):

  

            if s[i] == '+':

                curr_sign = 1

  

            elif s[i] == '-':

                curr_sign = -1

  

            elif s[i] == '(':

  

                stack.append(stack[-1] * curr_sign)

                curr_sign = 1

  

            elif s[i] == ')':

  

                stack.pop()

  

            elif s[i].isalpha():

  

                final_sign = stack[-1] * curr_sign

                sign[ord(s[i]) - ord('a')] = final_sign

  

                curr_sign = 1

  

            i += 1

  

        return sign

  

    # @param A : string

    # @param B : string

    # @return an integer

    def solve(self, A, B):

  

        if self.get_signs(A) == self.get_signs(B):

            return 1

  

        return 0