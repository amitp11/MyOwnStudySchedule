public class Solution {

    int[] parent, rank;

    public ArrayList<Integer> solve(int A, ArrayList<ArrayList<Integer>> B) {

        int m = B.size();

  

        parent = new int[A + 1];

        rank = new int[A + 1];

  

        for (int i = 1; i <= A; i++) {

            parent[i] = i;

        }

  

        int[][] edges = new int[m][4];

  

        for (int i = 0; i < m; i++) {

            edges[i][0] = B.get(i).get(0);

            edges[i][1] = B.get(i).get(1);

            edges[i][2] = B.get(i).get(2);

            edges[i][3] = i;

        }

  

        Arrays.sort(edges, (a, b) -> Integer.compare(a[2], b[2]));

  

        int[] ans = new int[m];

  

        int i = 0;

  

        while (i < m) {

            int j = i;

  

            while (j < m && edges[j][2] == edges[i][2]) {

                j++;

            }

  

            // Check all edges having the same weight

            for (int k = i; k < j; k++) {

                int u = edges[k][0];

                int v = edges[k][1];

                int index = edges[k][3];

  

                if (find(u) != find(v)) {

                    ans[index] = 1;

                }

            }

  

            // Merge only after checking the entire group

            for (int k = i; k < j; k++) {

                union(edges[k][0], edges[k][1]);

            }

  

            i = j;

        }

  

        ArrayList<Integer> result = new ArrayList<>();

  

        for (int x : ans) {

            result.add(x);

        }

  

        return result;

    }

  

    private int find(int x) {

        if (parent[x] != x) {

            parent[x] = find(parent[x]);

        }

        return parent[x];

    }

  

    private void union(int a, int b) {

        int rootA = find(a);

        int rootB = find(b);

  

        if (rootA == rootB) return;

  

        if (rank[rootA] < rank[rootB]) {

            parent[rootA] = rootB;

        } else if (rank[rootA] > rank[rootB]) {

            parent[rootB] = rootA;

        } else {

            parent[rootB] = rootA;

            rank[rootA]++;

        }

    }

}