public class Solution {

    // DO NOT MODIFY THE LIST. IT IS READ ONLY

    public int solve(final List<Integer> A) {

        int sum = 0;

  

        for (int num : A) {

            sum += num;

        }

  

        int target = sum / 2;

        int[] dp = new int[target + 1];

  

        Arrays.fill(dp, 100000);

        dp[0] = 0;

  

        for (int num : A) {

            for (int j = target; j >= num; j--) {

                if (dp[j - num] != 100000) {

                    dp[j] = Math.min(dp[j], dp[j - num] + 1);

                }

            }

        }

  

        for (int j = target; j >= 0; j--) {

            if (dp[j] != 100000) {

                return dp[j];

            }

        }

  

        return 0;

    }

}