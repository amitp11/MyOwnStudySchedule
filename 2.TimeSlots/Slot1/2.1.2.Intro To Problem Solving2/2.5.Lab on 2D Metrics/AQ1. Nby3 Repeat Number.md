class Solution:

    def repeatedNumber(self, A):

        n = len(A)

  

        # 1st pass: find candidates

        cand1 = cand2 = None

        cnt1 = cnt2 = 0

  

        for x in A:

            if cand1 == x:

                cnt1 += 1

            elif cand2 == x:

                cnt2 += 1

            elif cnt1 == 0:

                cand1 = x

                cnt1 = 1

            elif cnt2 == 0:

                cand2 = x

                cnt2 = 1

            else:

                cnt1 -= 1

                cnt2 -= 1

  

        # 2nd pass: verify

        c1 = c2 = 0

        for x in A:

            if x == cand1:

                c1 += 1

            elif x == cand2:

                c2 += 1

  

        if c1 > n // 3:

            return cand1

        if c2 > n // 3:

            return cand2

  

        return -1