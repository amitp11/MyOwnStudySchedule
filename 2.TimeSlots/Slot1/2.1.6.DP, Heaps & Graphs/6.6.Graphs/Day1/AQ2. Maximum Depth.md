public class Solution {

    public ArrayList<Integer> solve(int A, ArrayList<Integer> B, ArrayList<Integer> C, ArrayList<Integer> D, ArrayList<Integer> E, ArrayList<Integer> F) {

        ArrayList<ArrayList<Integer>> graph = new ArrayList<>();

  

        for (int i = 0; i <= A; i++) {

            graph.add(new ArrayList<>());

        }

  

        for (int i = 0; i < A - 1; i++) {

            int u = B.get(i);

            int v = C.get(i);

  

            graph.get(u).add(v);

            graph.get(v).add(u);

        }

  

        ArrayList<ArrayList<Integer>> levels = new ArrayList<>();

  

        boolean[] visited = new boolean[A + 1];

  

        Queue<Integer> queue = new LinkedList<>();

  

        queue.add(1);

        visited[1] = true;

  

        int maxDepth = 0;

  

        while (!queue.isEmpty()) {

  

            int size = queue.size();

  

            ArrayList<Integer> currentLevel = new ArrayList<>();

  

            for (int i = 0; i < size; i++) {

  

                int node = queue.poll();

  

                currentLevel.add(D.get(node - 1));

  

                for (int child : graph.get(node)) {

  

                    if (!visited[child]) {

                        visited[child] = true;

                        queue.add(child);

                    }

                }

            }

  

            Collections.sort(currentLevel);

  

            levels.add(currentLevel);

  

            maxDepth++;

        }

  

        ArrayList<Integer> result = new ArrayList<>();

  

        for (int i = 0; i < E.size(); i++) {

  

            int level = E.get(i) % maxDepth;

            int x = F.get(i);

  

            ArrayList<Integer> values = levels.get(level);

  

            int left = 0;

            int right = values.size() - 1;

  

            int answer = -1;

  

            while (left <= right) {

  

                int mid = left + (right - left) / 2;

  

                if (values.get(mid) >= x) {

  

                    answer = values.get(mid);

                    right = mid - 1;

  

                } else {

  

                    left = mid + 1;

                }

            }

  

            result.add(answer);

        }

  

        return result;

    }

}