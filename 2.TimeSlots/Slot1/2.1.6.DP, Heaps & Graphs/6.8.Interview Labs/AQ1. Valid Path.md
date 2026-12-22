public class Solution {

    public String solve(int A, int B, int C, int D,

                        ArrayList<Integer> E, ArrayList<Integer> F) {

  

        boolean[][] blocked = new boolean[A + 1][B + 1];

        boolean[][] visited = new boolean[A + 1][B + 1];

  

        int radiusSquare = D * D;

  

        for (int i = 0; i <= A; i++) {

            for (int j = 0; j <= B; j++) {

                for (int k = 0; k < C; k++) {

                    int dx = i - E.get(k);

                    int dy = j - F.get(k);

  

                    if (dx * dx + dy * dy <= radiusSquare) {

                        blocked[i][j] = true;

                        break;

                    }

                }

            }

        }

  

        if (blocked[0][0] || blocked[A][B]) {

            return "NO";

        }

  

        int[] dx = {-1, -1, -1, 0, 0, 1, 1, 1};

        int[] dy = {-1, 0, 1, -1, 1, -1, 0, 1};

  

        Queue<int[]> queue = new LinkedList<>();

        queue.offer(new int[]{0, 0});

        visited[0][0] = true;

  

        while (!queue.isEmpty()) {

            int[] cell = queue.poll();

            int x = cell[0];

            int y = cell[1];

  

            if (x == A && y == B) {

                return "YES";

            }

  

            for (int k = 0; k < 8; k++) {

                int nx = x + dx[k];

                int ny = y + dy[k];

  

                if (nx >= 0 && nx <= A &&

                    ny >= 0 && ny <= B &&

                    !blocked[nx][ny] &&

                    !visited[nx][ny]) {

  

                    visited[nx][ny] = true;

                    queue.offer(new int[]{nx, ny});

                }

            }

        }

  

        return "NO";

    }

}