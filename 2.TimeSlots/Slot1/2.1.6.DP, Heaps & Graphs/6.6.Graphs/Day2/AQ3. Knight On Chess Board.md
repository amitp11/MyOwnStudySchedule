public class Solution {

    public int knight(int A, int B, int C, int D, int E, int F) {

        if (C < 1 || C > A || D < 1 || D > B ||

            E < 1 || E > A || F < 1 || F > B) {

            return -1;

        }

  

        if (C == E && D == F) return 0;

  

        int[] dx = {-2, -2, -1, -1, 1, 1, 2, 2};

        int[] dy = {-1, 1, -2, 2, -2, 2, -1, 1};

  

        boolean[][] visited = new boolean[A + 1][B + 1];

        Queue<int[]> queue = new ArrayDeque<>();

  

        queue.offer(new int[]{C, D, 0});

        visited[C][D] = true;

  

        while (!queue.isEmpty()) {

            int[] current = queue.poll();

  

            int x = current[0];

            int y = current[1];

            int steps = current[2];

  

            for (int i = 0; i < 8; i++) {

                int nx = x + dx[i];

                int ny = y + dy[i];

  

                if (nx >= 1 && nx <= A &&

                    ny >= 1 && ny <= B &&

                    !visited[nx][ny]) {

  

                    if (nx == E && ny == F) {

                        return steps + 1;

                    }

  

                    visited[nx][ny] = true;

                    queue.offer(new int[]{nx, ny, steps + 1});

                }

            }

        }

  

        return -1;

    }

}