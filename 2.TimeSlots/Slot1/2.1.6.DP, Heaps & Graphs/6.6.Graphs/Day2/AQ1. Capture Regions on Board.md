public class Solution {

    public void solve(ArrayList<ArrayList<Character>> a) {

        int n = a.size();

        if (n == 0) return;

  

        int m = a.get(0).size();

        Queue<Integer> queue = new ArrayDeque<>();

  

        for (int i = 0; i < n; i++) {

            if (a.get(i).get(0) == 'O') {

                a.get(i).set(0, '#');

                queue.offer(i * m);

            }

  

            if (a.get(i).get(m - 1) == 'O') {

                a.get(i).set(m - 1, '#');

                queue.offer(i * m + m - 1);

            }

        }

  

        for (int j = 0; j < m; j++) {

            if (a.get(0).get(j) == 'O') {

                a.get(0).set(j, '#');

                queue.offer(j);

            }

  

            if (a.get(n - 1).get(j) == 'O') {

                a.get(n - 1).set(j, '#');

                queue.offer((n - 1) * m + j);

            }

        }

  

        int[] dr = {-1, 1, 0, 0};

        int[] dc = {0, 0, -1, 1};

  

        while (!queue.isEmpty()) {

            int cell = queue.poll();

            int r = cell / m;

            int c = cell % m;

  

            for (int d = 0; d < 4; d++) {

                int nr = r + dr[d];

                int nc = c + dc[d];

  

                if (nr >= 0 && nr < n &&

                    nc >= 0 && nc < m &&

                    a.get(nr).get(nc) == 'O') {

  

                    a.get(nr).set(nc, '#');

                    queue.offer(nr * m + nc);

                }

            }

        }

  

        for (int i = 0; i < n; i++) {

            for (int j = 0; j < m; j++) {

                if (a.get(i).get(j) == 'O') {

                    a.get(i).set(j, 'X');

                } else if (a.get(i).get(j) == '#') {

                    a.get(i).set(j, 'O');

                }

            }

        }

    }

}