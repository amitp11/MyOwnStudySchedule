public class Solution {

    public int numDecodings(String A) {

        final int MOD = 1000000007;

        int n = A.length();

  

        if (A.charAt(0) == '0') return 0;

  

        long prev2 = 1;

        long prev1 = 1;

  

        for (int i = 1; i < n; i++) {

            long curr = 0;

  

            if (A.charAt(i) != '0') {

                curr = prev1;

            }

  

            int twoDigit = (A.charAt(i - 1) - '0') * 10

                         + (A.charAt(i) - '0');

  

            if (twoDigit >= 10 && twoDigit <= 26) {

                curr = (curr + prev2) % MOD;

            }

  

            prev2 = prev1;

            prev1 = curr;

        }

  

        return (int) prev1;

    }

}