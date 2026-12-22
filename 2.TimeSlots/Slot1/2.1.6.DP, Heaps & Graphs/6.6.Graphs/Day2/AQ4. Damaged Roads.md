public class Solution {

    public int solve(ArrayList<Integer> A, ArrayList<Integer> B) {

        final long MOD = 1000000007L;

  

        Collections.sort(A);

        Collections.sort(B);

  

        int n = A.size();

        int m = B.size();

  

        int i = 0, j = 0;

        long rows = n + 1;

        long cols = m + 1;

        long cost = 0;

  

        while (i < n && j < m) {

            if (A.get(i) <= B.get(j)) {

                cost = (cost + A.get(i) * cols) % MOD;

                rows--;

                i++;

            } else {

                cost = (cost + B.get(j) * rows) % MOD;

                cols--;

                j++;

            }

        }

  

        while (i < n) {

            cost = (cost + A.get(i) * cols) % MOD;

            i++;

        }

  

        while (j < m) {

            cost = (cost + B.get(j) * rows) % MOD;

            j++;

        }

  

        return (int) cost;

    }

}