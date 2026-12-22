public class Solution {

    public int solve(ArrayList<Integer> A) {

        int n = A.size();

  

        ArrayList<ArrayList<Integer>> graph = new ArrayList<>();

  

        for (int i = 0; i < n; i++) {

            graph.add(new ArrayList<>());

        }

  

        for (int i = 0; i < n; i++) {

            int parent = A.get(i);

  

            if (parent != -1) {

                graph.get(i).add(parent);

                graph.get(parent).add(i);

            }

        }

  

        int farthest = bfs(0, graph)[0];

  

        int[] result = bfs(farthest, graph);

  

        return result[1];

    }

  

    private int[] bfs(int start, ArrayList<ArrayList<Integer>> graph) {

        int n = graph.size();

        int[] dist = new int[n];

        Arrays.fill(dist, -1);

  

        Queue<Integer> queue = new ArrayDeque<>();

        queue.offer(start);

        dist[start] = 0;

  

        int farthest = start;

        int maxDist = 0;

  

        while (!queue.isEmpty()) {

            int node = queue.poll();

  

            for (int next : graph.get(node)) {

                if (dist[next] == -1) {

                    dist[next] = dist[node] + 1;

                    queue.offer(next);

  

                    if (dist[next] > maxDist) {

                        maxDist = dist[next];

                        farthest = next;

                    }

                }

            }

        }

  

        return new int[]{farthest, maxDist};

    }

}