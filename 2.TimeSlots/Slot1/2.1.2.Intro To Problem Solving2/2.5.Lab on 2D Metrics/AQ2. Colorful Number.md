class Solution:

    def colorful(self, A):

        s = str(A)

        n = len(s)

        seen = set()

  

        for i in range(n):

            prod = 1

            for j in range(i, n):

                prod *= int(s[j])

                if prod in seen:

                    return 0

                seen.add(prod)

  

	        return 1