public class Solution {

    // DO NOT MODIFY THE LIST. IT IS READ ONLY

    public int solve(ArrayList<Integer> A, final int B, final int C) {

        int current = B;

  

        while (current != C && current != 1) {

            current = A.get(current - 1);

        }

  

        return current == C ? 1 : 0;

    }

}