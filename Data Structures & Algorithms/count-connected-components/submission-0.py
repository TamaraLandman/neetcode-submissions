class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # Union find
        # assume each node is its own component - so start with n components
        # When we process an edge, merge then if not already in the same set and decrease # of components

        par = [i for i in range(n)]
        rank = [1] * n

        # return the root parent
        def find(n1):
            res = n1

            while res != par[res]:
                # update cur pointer to the parent
                # before going to parent, set the parent of result == its grandparent - so it basically skips some steps - if it exists
                res = par[par[res]]
                res = par[res]

            return res

        def union(n1, n2):
            p1, p2 = find(n1), find(n2)
            # now, merge these together
            # first check if they are already merged. i.e have the same parent
            if p1 == p2:
                return 0

            # merge acc to rank
            if rank[p2] > rank[p1]:
                par[p1] = p2
                rank[p2] += rank[p1]
            else:
                par[p2] = p1
                rank[p1] += rank[p2]
            return 1

        res = n
        for n1, n2 in edges:
            res -= union(n1, n2)

        return res



        