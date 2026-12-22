public class Solution {

    public int black(ArrayList<String> A) {

        int n = A.size();

        int m = A.get(0).length();

  

        boolean[][] visited = new boolean[n][m];

        int count = 0;

  

        int[] dr = {-1, 1, 0, 0};

        int[] dc = {0, 0, -1, 1};

  

        Queue<Integer> queue = new ArrayDeque<>();

  

        for (int i = 0; i < n; i++) {

            for (int j = 0; j < m; j++) {

  

                if (A.get(i).charAt(j) == 'X' && !visited[i][j]) {

                    count++;

                    visited[i][j] = true;

                    queue.offer(i * m + j);

  

                    while (!queue.isEmpty()) {

                        int cell = queue.poll();

                        int r = cell / m;

                        int c = cell % m;

  

                        for (int d = 0; d < 4; d++) {

                            int nr = r + dr[d];

                            int nc = c + dc[d];

  

                            if (nr >= 0 && nr < n &&

                                nc >= 0 && nc < m &&

                                A.get(nr).charAt(nc) == 'X' &&

                                !visited[nr][nc]) {

  

                                visited[nr][nc] = true;

                                queue.offer(nr * m + nc);

                            }

                        }

                    }

                }

            }

        }

  

        return count;

    }

}