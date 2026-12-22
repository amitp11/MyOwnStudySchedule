public class Solution {

    public String solve(int A) {

        Queue<String> queue = new ArrayDeque<>();

        queue.offer("1");

        queue.offer("2");

  

        String half = "";

  

        for (int i = 0; i < A; i++) {

            half = queue.poll();

            queue.offer(half + "1");

            queue.offer(half + "2");

        }

  

        return half + new StringBuilder(half).reverse().toString();

    }

}